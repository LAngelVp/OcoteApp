import { ChangeDetectionStrategy as OcoteChangeDetection } from '@angular/core';
import { Component, input } from '@angular/core';

@Component({
  changeDetection: OcoteChangeDetection.OnPush,
  selector: 'ocote-form-note',
  template: `<p role="note">{{ text() }}</p>`,
  styles: [`:host{display:block;grid-column:1/-1;min-width:0}p{margin:0 0 16px;padding:12px 16px;border:1px solid var(--ocote-border);border-radius:var(--ocote-radius-md);box-shadow:var(--ocote-shadow-xs);background:var(--ocote-surface-secondary);color:var(--ocote-text);font:inherit;font-size:14px;line-height:1.5;overflow-wrap:anywhere}`],
})
export class FormNoteComponent {
  readonly text = input.required<string>();
}