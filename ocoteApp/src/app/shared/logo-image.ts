import { Directive, ElementRef, inject, OnDestroy } from '@angular/core';

export function removeLogoMatte(image: ImageData): ImageData {
  const pixels = image.data;
  const background = Array.from(pixels.slice(0, 3));
  for (let offset = 0; offset < pixels.length; offset += 4) {
    if (!pixels[offset + 3]) continue;
    const distance = Math.max(...background.map((channel, index) => Math.abs(pixels[offset + index] - channel)));
    if (distance <= 24) pixels[offset + 3] = 0;
    else if (distance < 48) {
      const alpha = (distance - 24) / 24;
      for (let channel = 0; channel < 3; channel++) pixels[offset + channel] = (pixels[offset + channel] - background[channel] * (1 - alpha)) / alpha;
      pixels[offset + 3] *= alpha;
    }
  }
  return image;
}

@Directive({ selector: 'img[ocoteLogo]', host: { '(load)': 'removeBackground()' } })
export class LogoImage implements OnDestroy {
  private readonly image = inject<ElementRef<HTMLImageElement>>(ElementRef).nativeElement;
  private generation = 0;
  private url?: string;

  removeBackground(): void {
    const source = this.image.currentSrc;
    if (!['ocote-icon.png', 'ocote-text.webp', 'ocote-complete.webp'].some(name => source === new URL('/logos/' + name, document.baseURI).href)) return;
    const generation = ++this.generation;
    const canvas = document.createElement('canvas');
    canvas.width = this.image.naturalWidth; canvas.height = this.image.naturalHeight;
    const context = canvas.getContext('2d');
    if (!context || !canvas.width || !canvas.height) return;
    context.drawImage(this.image, 0, 0);
    context.putImageData(removeLogoMatte(context.getImageData(0, 0, canvas.width, canvas.height)), 0, 0);
    canvas.toBlob(blob => {
      if (!blob || generation !== this.generation || this.image.currentSrc !== source) return;
      if (this.url) URL.revokeObjectURL(this.url);
      this.url = URL.createObjectURL(blob);
      this.image.src = this.url;
    }, 'image/png');
  }

  ngOnDestroy(): void {
    ++this.generation;
    if (this.url) URL.revokeObjectURL(this.url);
  }
}