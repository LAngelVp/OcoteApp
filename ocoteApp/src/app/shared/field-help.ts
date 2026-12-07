import { ChangeDetectionStrategy as OcoteChangeDetection } from '@angular/core';
import { Component, input } from '@angular/core';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';

@Component({
  changeDetection: OcoteChangeDetection.OnPush,
  selector: 'ocote-field-help',
  imports: [MatIconModule, MatTooltipModule],
  template: `<button type="button" [attr.aria-label]="'Ayuda sobre ' + label()" [matTooltip]="text()"
    #help="matTooltip" [matTooltipShowDelay]="150" (click)="help.toggle(); $event.stopPropagation()">
    <mat-icon aria-hidden="true">help_outline</mat-icon>
  </button>`,
  styles: [`:host{display:inline-flex;flex:0 0 auto;align-self:start;vertical-align:middle;margin-inline-start:4px}button{display:inline-grid;place-items:center;box-sizing:border-box;width:32px;height:32px;min-width:32px;min-height:32px;padding:6px;border:0;border-radius:var(--ocote-radius-sm);background:var(--ocote-surface);color:var(--ocote-text-secondary);cursor:pointer}button:hover{background:var(--ocote-surface-secondary)}button:focus-visible,button.cdk-keyboard-focused{outline:3px solid var(--ocote-focus);outline-offset:2px}mat-icon{width:18px;height:18px;font-size:18px;line-height:18px}`],
})
export class FieldHelpComponent {
  readonly label = input.required<string>();
  readonly text = input.required<string>();
}