import { bootstrapApplication } from '@angular/platform-browser';
import { AppComponent } from './app/app.component';
import { provideRouter } from '@angular/router';
import { provideHttpClient } from '@angular/common/http';
import { importProvidersFrom } from '@angular/core';
import { FormsModule, ReactiveFormsModule } from '@angular/forms';

bootstrapApplication(AppComponent, {
  providers: [
    provideRouter([
      { path: '', redirectTo: 'estudiantes', pathMatch: 'full' },
      { path: 'estudiantes', loadComponent: () => import('./app/components/student-list/student-list.component').then(m => m.StudentListComponent) },
      { path: 'estudiantes/nuevo', loadComponent: () => import('./app/components/student-form/student-form.component').then(m => m.StudentFormComponent) },
      { path: 'estudiantes/editar/:id', loadComponent: () => import('./app/components/student-form/student-form.component').then(m => m.StudentFormComponent) },
    ]),
    provideHttpClient(),
    importProvidersFrom(FormsModule, ReactiveFormsModule),
  ]
}).catch(err => console.error(err));
