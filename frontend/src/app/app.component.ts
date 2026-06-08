import { Component } from '@angular/core';
import { RouterModule } from '@angular/router';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterModule],
  template: `
    <header class="header">
      <div class="container">
        <div class="header-brand">
          <div class="logo">&#x1F393;</div>
          <h1>Sistema <span>de Registro de Estudiantes</span></h1>
        </div>
        <nav class="header-actions">
          <a routerLink="/estudiantes" class="btn btn-primary btn-sm">
            &#x1F4CB; Lista
          </a>
          <a routerLink="/estudiantes/nuevo" class="btn btn-success btn-sm">
            &#x2795; Nuevo
          </a>
        </nav>
      </div>
    </header>
    <div class="container">
      <router-outlet></router-outlet>
    </div>
  `
})
export class AppComponent {}
