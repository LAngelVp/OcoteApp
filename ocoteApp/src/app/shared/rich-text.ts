import { Component, computed, input, ChangeDetectionStrategy } from '@angular/core';
import { NgTemplateOutlet } from '@angular/common';

export const RICH_PREFIX = 'OCOTE_RICH_V1:';
export interface TextRun { text: string; bold?: boolean; italic?: boolean; href?: string; }
export interface TextBlock { kind: 'paragraph' | 'heading' | 'bullet' | 'number'; runs: TextRun[]; }
export function safeLink(value: unknown): string | undefined {
  if (typeof value !== 'string' || value.length > 2048 || /[\s\\\x00-\x1f]/.test(value)) return undefined;
  try { const url = new URL(value); return url.protocol === 'https:' && !!url.hostname && !url.username && !url.password ? value : undefined; }
  catch { return undefined; }
}
export function textBlocks(value: unknown): TextBlock[] {
  const plain = typeof value === 'string' ? value : '';
  if (plain.startsWith(RICH_PREFIX)) {
    try {
      const data = JSON.parse(plain.slice(RICH_PREFIX.length));
      if (data && Array.isArray(data.blocks) && data.blocks.length <= 200) {
        let count = 0;
        return data.blocks.map((block: TextBlock) => {
          if (!['paragraph','heading','bullet','number'].includes(block.kind) || !Array.isArray(block.runs)) throw Error('Invalid document');
          return { kind:block.kind, runs:block.runs.map(run => {
            if (++count > 500 || typeof run.text !== 'string') throw Error('Invalid document');
            return { text:run.text, bold:run.bold === true, italic:run.italic === true, href:safeLink(run.href) };
          }) };
        });
      }
    } catch { }
  }
  return [{kind:'paragraph',runs:[{text:plain}]}];
}

@Component({
  selector:'ocote-rich-text', changeDetection:ChangeDetectionStrategy.OnPush,
  template:`@if (emptyLabel() && !hasText()) { <p class="muted">{{ emptyLabel() }}</p> }
  @else { @for (block of blocks(); track $index) {
    @switch (block.kind) {
      @case ('heading') { <h3><ng-container [ngTemplateOutlet]="runs" [ngTemplateOutletContext]="{block:block}" /></h3> }
      @case ('bullet') { <ul><li><ng-container [ngTemplateOutlet]="runs" [ngTemplateOutletContext]="{block:block}" /></li></ul> }
      @case ('number') { <ol [start]="number($index)"><li><ng-container [ngTemplateOutlet]="runs" [ngTemplateOutletContext]="{block:block}" /></li></ol> }
      @default { <p><ng-container [ngTemplateOutlet]="runs" [ngTemplateOutletContext]="{block:block}" /></p> }
    }
  } }<ng-template #runs let-block="block">@for (run of block.runs; track $index) {
    @if (run.href) { <a [href]="run.href" target="_blank" rel="noopener noreferrer" [class.bold]="run.bold" [class.italic]="run.italic">{{run.text}}</a> }
    @else { <span [class.bold]="run.bold" [class.italic]="run.italic">{{run.text}}</span> }
  }</ng-template>`,
  imports:[NgTemplateOutlet],
  styles:[`:host{display:block;overflow-wrap:anywhere;white-space:pre-wrap}.bold{font-weight:700}.italic{font-style:italic}h3{font-size:1.125rem}a{color:var(--ocote-primary-dark);text-decoration:underline}p,ul,ol{margin:.5rem 0}`],
})
export class RichText {
  readonly value = input<unknown>('');
  readonly emptyLabel = input('');
  readonly blocks = computed(() => textBlocks(this.value()));
  readonly hasText = computed(() => this.blocks().some(block => block.runs.some(run => run.text.trim())));
  number(index: number): number {
    let result=1;
    for (let previous=index-1;previous>=0 && this.blocks()[previous].kind === 'number';previous--) result++;
    return result;
  }
}