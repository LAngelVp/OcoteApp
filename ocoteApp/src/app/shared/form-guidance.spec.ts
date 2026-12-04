import { Component } from '@angular/core';
import { FocusMonitor } from '@angular/cdk/a11y';
import { fakeAsync, TestBed, tick } from '@angular/core/testing';
import { provideNoopAnimations } from '@angular/platform-browser/animations';
import { FieldHelpComponent } from './field-help';
import { FormNoteComponent } from './form-note';
import { fieldGuidance, formGuidance } from './form-guidance';
import { removeLogoMatte } from './logo-image';

@Component({
  imports: [FormNoteComponent, FieldHelpComponent],
  template: `<form (submit)="submitted = true; $event.preventDefault()">
    <ocote-form-note text="Registra el departamento. Al guardar quedara disponible para organizar al equipo." />
    <label for="guidance-name">Nombre</label><ocote-field-help label="Nombre" text="Escribe el nombre que reconoce tu equipo para identificar este departamento." />
    <input id="guidance-name"><button type="submit">Guardar</button>
  </form>`,
})
class GuidanceHost {
  submitted = false;
}

function contrast(foreground: string, background: string): number {
  const luminance = (color: string) => {
    const values = color.match(/[\d.]+/g)!.slice(0, 3).map(Number).map(value => {
      const channel = value / 255;
      return channel <= 0.04045 ? channel / 12.92 : ((channel + 0.055) / 1.055) ** 2.4;
    });
    return values[0] * 0.2126 + values[1] * 0.7152 + values[2] * 0.0722;
  };
  const values = [luminance(foreground), luminance(background)].sort((left, right) => right - left);
  return (values[0] + 0.05) / (values[1] + 0.05);
}

describe('Official logo transparency', () => {
  it('removes the embedded light matte while retaining solid brand colors', () => {
    const pixels = new ImageData(new Uint8ClampedArray([
      246, 244, 240, 255, 234, 232, 228, 255,
      184, 90, 30, 255, 46, 90, 68, 255,
    ]), 4, 1);
    const result = removeLogoMatte(pixels).data;
    expect(result[3]).toBe(0); expect(result[7]).toBe(0);
    expect(Array.from(result.slice(8))).toEqual([184, 90, 30, 255, 46, 90, 68, 255]);
  });
});

describe('Shared form guidance', () => {
  const setup = () => {
    TestBed.configureTestingModule({ imports: [GuidanceHost], providers: [provideNoopAnimations()] });
    const fixture = TestBed.createComponent(GuidanceHost);
    fixture.detectChanges();
    return fixture;
  };

  it('renders a non-interactive note in the existing theme with AA text contrast', () => {
    const fixture = setup();
    const note = fixture.nativeElement.querySelector('[role="note"]') as HTMLElement;
    expect(note.textContent).toContain('Al guardar quedara disponible');
    expect(note.tabIndex).toBe(-1);
    const style = getComputedStyle(note);
    expect(contrast(style.color, style.backgroundColor)).toBeGreaterThanOrEqual(4.5);
    expect(style.borderTopStyle).toBe('solid');
    expect(style.borderRadius).toBe('12px');
    expect(style.boxShadow).not.toBe('none');
  });

  it('keeps the existing label and offers a named button that never submits', () => {
    const fixture = setup();
    const button = fixture.nativeElement.querySelector('ocote-field-help button') as HTMLButtonElement;
    expect(button.type).toBe('button');
    expect(button.getAttribute('aria-label')).toBe('Ayuda sobre Nombre');
    expect(button.closest('label')).toBeNull();
    expect(fixture.nativeElement.querySelector('label').textContent).toBe('Nombre');
    button.click();
    expect(fixture.componentInstance.submitted).toBeFalse();
    const style = getComputedStyle(button);
    expect(contrast(style.color, style.backgroundColor)).toBeGreaterThanOrEqual(4.5);
    expect(style.borderRadius).toBe('8px');
    expect(style.width).toBe('32px');
    expect(style.height).toBe('32px');
  });

  it('is keyboard-focusable with a visible outline and Spanish tooltip', fakeAsync(() => {
    const fixture = setup();
    const button = fixture.nativeElement.querySelector('ocote-field-help button') as HTMLButtonElement;
    TestBed.inject(FocusMonitor).focusVia(button, 'keyboard');
    button.dispatchEvent(new FocusEvent('focus'));
    tick(200);
    fixture.detectChanges();
    expect(document.activeElement).toBe(button);
    expect(button.tabIndex).toBe(0);
    expect(getComputedStyle(button).outlineStyle).toBe('solid');
    expect(document.body.textContent).toContain('Escribe el nombre que reconoce tu equipo');
    expect(button.getAttribute('aria-describedby')).toBeTruthy();
    const surface = document.querySelector('.mat-mdc-tooltip-surface') as HTMLElement;
    expect(surface.textContent).toContain('Escribe el nombre que reconoce tu equipo');
    const style = getComputedStyle(surface);
    expect(contrast(style.color, style.backgroundColor)).toBeGreaterThanOrEqual(4.5);
    expect(style.borderRadius).toBe('8px');
    button.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
    button.blur();
    tick(300);
  }));

  it('distinguishes selecting, saving, testing and irreversible actions', () => {
    expect(formGuidance('Seleccionar objetivo')).toContain('todavia no se crea');
    expect(formGuidance('Probar destino privado')).toContain('no activa');
    expect(formGuidance('Aprobar cambio de fecha')).toContain('se actualiza la fecha vigente');
    expect(formGuidance('Rechazar solicitud')).toContain('vigente no cambia');
    expect(formGuidance('Completar definitivamente · Plan anual')).toContain('sin reapertura');
    expect(formGuidance('Crear tarea · Prioridad normal')).toContain('no se declara completado');
    expect(formGuidance('Crear · Departamentos')).toContain('Organiza a las personas');
    expect(fieldGuidance({ key:'authorization_endpoint__url',label:'Autorizacion: URL HTTPS exacta' })).toContain('direccion segura completa');
    expect(fieldGuidance({ key:'value',label:'organization_timezone' })).toContain('zona horaria');
  });
});