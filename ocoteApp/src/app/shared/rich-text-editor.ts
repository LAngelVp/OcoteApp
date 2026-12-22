import { AfterViewInit, ChangeDetectionStrategy, Component, ElementRef, forwardRef, input, signal, ViewChild } from '@angular/core';
import { ControlValueAccessor, NG_VALUE_ACCESSOR } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';
import { RICH_PREFIX, safeLink, TextBlock, textBlocks, TextRun } from './rich-text';

@Component({
  selector:'ocote-rich-editor', changeDetection:ChangeDetectionStrategy.OnPush,
  imports:[MatButtonModule,MatIconModule,MatTooltipModule],
  providers:[{provide:NG_VALUE_ACCESSOR,useExisting:forwardRef(() => RichTextEditor),multi:true}],
  template:`<div class="tools" role="toolbar" aria-label="Formato de descripcion">
    @for (tool of tools; track tool.command) { <button mat-icon-button type="button" [attr.aria-label]="tool.label" [matTooltip]="tool.label" [disabled]="disabled()" (mousedown)="$event.preventDefault()" (click)="format(tool.command)"><mat-icon>{{tool.icon}}</mat-icon></button> }
    <button mat-icon-button type="button" aria-label="Insertar enlace HTTPS" matTooltip="Enlace HTTPS" [disabled]="disabled()" (mousedown)="$event.preventDefault()" (click)="linkOpen.set(!linkOpen())"><mat-icon>link</mat-icon></button>
  </div>@if (linkOpen()) { <div class="link"><label>Direccion HTTPS<input #url type="url" autocomplete="off"></label><button mat-button type="button" [disabled]="disabled()" (click)="link(url.value)">Insertar enlace</button></div> }
  <div #surface class="surface" role="textbox" [attr.aria-label]="label()" aria-multiline="true" [attr.contenteditable]="!disabled()" [attr.aria-disabled]="disabled()" tabindex="0" (input)="capture()" (blur)="touched()" (paste)="paste($event)" (drop)="$event.preventDefault()"></div>
  @if (error()) { <p class="problem" role="alert">{{error()}}</p> }`,
  styles:[`:host{display:block;min-width:0}.tools{display:flex;flex-wrap:wrap;border-bottom:1px solid var(--ocote-border)}.surface{min-height:180px;max-height:440px;overflow:auto;padding:12px;border:1px solid var(--ocote-border);border-radius:8px;background:var(--ocote-surface);color:var(--ocote-text);overflow-wrap:anywhere}.surface:focus-visible{outline:3px solid var(--ocote-focus,#2B5B84);outline-offset:2px}.link{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}input{max-width:100%}`],
})
export class RichTextEditor implements ControlValueAccessor, AfterViewInit {
  readonly label = input('Descripcion de la tarea');
  @ViewChild('surface') surface?: ElementRef<HTMLElement>;
  readonly disabled = signal(false);
  readonly error = signal('');
  readonly linkOpen = signal(false);
  readonly tools = [
    {command:'bold',label:'Negrita',icon:'format_bold'},
    {command:'italic',label:'Cursiva',icon:'format_italic'},
    {command:'heading',label:'Encabezado',icon:'title'},
    {command:'paragraph',label:'Parrafo',icon:'notes'},
    {command:'insertUnorderedList',label:'Lista con vinetas',icon:'format_list_bulleted'},
    {command:'insertOrderedList',label:'Lista numerada',icon:'format_list_numbered'},
  ];
  private value = '';
  private changed: (value: string) => void = () => {};
  touched: () => void = () => {};
  writeValue(value: unknown): void { this.value = typeof value === 'string' ? value : ''; this.paint(); }
  registerOnChange(action: (value: string) => void): void { this.changed = action; }
  registerOnTouched(action: () => void): void { this.touched = action; }
  setDisabledState(value: boolean): void { this.disabled.set(value); }
  ngAfterViewInit(): void { this.paint(); }
  private paint(): void {
    const surface = this.surface?.nativeElement;
    if (!surface) return;
    surface.replaceChildren();
    let list: HTMLElement | undefined;
    for (const block of textBlocks(this.value)) {
      const element = document.createElement(block.kind === 'heading' ? 'h3' : block.kind === 'bullet' || block.kind === 'number' ? 'li' : 'p');
      for (const run of block.runs) {
        let child: HTMLElement = document.createElement(run.href ? 'a' : 'span');
        child.textContent = run.text;
        if (run.href) child.setAttribute('href',run.href);
        if (run.bold) { const strong = document.createElement('strong'); strong.append(child); child = strong; }
        if (run.italic) { const emphasis = document.createElement('em'); emphasis.append(child); child = emphasis; }
        element.append(child);
      }
      if (block.kind === 'bullet' || block.kind === 'number') {
        const tag = block.kind === 'bullet' ? 'UL' : 'OL';
        if (list?.tagName !== tag) { list = document.createElement(tag); surface.append(list); }
        list.append(element);
      } else { list = undefined; surface.append(element); }
    }
  }
  format(command: string): void {
    if (this.disabled() || !this.tools.some(tool => tool.command === command)) return;
    this.surface?.nativeElement.focus();
    document.execCommand(command === 'heading' || command === 'paragraph' ? 'formatBlock' : command,false,command === 'heading' ? 'h3' : command === 'paragraph' ? 'p' : undefined);
    this.capture();
  }
  paste(event: ClipboardEvent): void {
    event.preventDefault();
    if (!this.disabled()) { document.execCommand('insertText',false,event.clipboardData?.getData('text/plain') ?? ''); this.capture(); }
  }
  link(value: string): void {
    const href = safeLink(value);
    if (!href || this.disabled()) { this.error.set('Solo se permiten enlaces HTTPS sin credenciales.'); return; }
    const surface = this.surface?.nativeElement;
    if (!surface) return;
    const block = document.createElement('p'), anchor = document.createElement('a');
    anchor.textContent = href; anchor.href = href; block.append(anchor); surface.append(block);
    this.linkOpen.set(false); this.capture();
  }
  capture(): void {
    const surface = this.surface?.nativeElement;
    if (!surface || this.disabled()) return;
    const blocks: TextBlock[] = [];
    const runs = (node: Node, marks: Omit<TextRun,'text'> = {}): TextRun[] => {
      if (node.nodeType === Node.TEXT_NODE) return [{text:node.textContent ?? '',...marks}];
      if (!(node instanceof HTMLElement) || ['SCRIPT','STYLE','IFRAME','OBJECT','SVG','IMG','FORM'].includes(node.tagName)) return [];
      const selected = {...marks};
      if (['B','STRONG'].includes(node.tagName)) selected.bold = true;
      if (['I','EM'].includes(node.tagName)) selected.italic = true;
      if (node.tagName === 'A') selected.href = safeLink(node.getAttribute('href'));
      if (node.tagName === 'BR') return [{text:'\n',...selected}];
      return [...node.childNodes].flatMap(child => runs(child,selected));
    };
    for (const node of surface.childNodes) {
      if (node instanceof HTMLElement && ['UL','OL'].includes(node.tagName)) {
        for (const child of node.children) blocks.push({kind:node.tagName === 'UL' ? 'bullet' : 'number',runs:runs(child)});
      } else blocks.push({kind:node instanceof HTMLElement && /^H[1-6]$/.test(node.tagName) ? 'heading' : 'paragraph',runs:runs(node)});
    }
    const clean = blocks.filter(block => block.runs.length);
    const value = clean.length ? RICH_PREFIX + JSON.stringify({blocks:clean}) : '';
    if (value.length > 10000 || clean.length > 200 || clean.reduce((count,block) => count + block.runs.length,0) > 500) {
      this.error.set('La descripcion supera el limite de 10000 caracteres incluyendo formato.');
      this.changed(value); return;
    }
    this.error.set(''); this.value = value; this.changed(value);
  }
}