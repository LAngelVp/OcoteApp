import { ChangeDetectionStrategy as OcoteChangeDetection } from '@angular/core';
import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';

@Component({
  changeDetection: OcoteChangeDetection.OnPush,
    selector: 'app-root',
    imports: [RouterOutlet],
    template: '<router-outlet />'
})
export class AppComponent {
  title = 'OCOTE';
}
