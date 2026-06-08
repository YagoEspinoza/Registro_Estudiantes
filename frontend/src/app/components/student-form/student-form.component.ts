import { Component, OnInit, OnDestroy } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ReactiveFormsModule, FormBuilder, FormGroup, Validators } from '@angular/forms';
import { ActivatedRoute, Router, RouterModule } from '@angular/router';
import { Subject } from 'rxjs';
import { takeUntil } from 'rxjs/operators';
import { StudentService } from '../../services/student.service';

@Component({
  selector: 'app-student-form',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, RouterModule],
  templateUrl: './student-form.component.html',
  styleUrls: ['./student-form.component.css']
})
export class StudentFormComponent implements OnInit, OnDestroy {
  form: FormGroup;
  isEdit = false;
  studentId = '';
  loading = false;
  submitting = false;
  error = '';
  private destroy$ = new Subject<void>();

  constructor(
    private fb: FormBuilder,
    private studentService: StudentService,
    private route: ActivatedRoute,
    private router: Router
  ) {
    this.form = this.fb.group({
      nombre: ['', [Validators.required, Validators.maxLength(100)]],
      apellido: ['', [Validators.required, Validators.maxLength(100)]],
      edad: ['', [Validators.required, Validators.min(1), Validators.max(120)]],
      carrera: ['', [Validators.required, Validators.maxLength(100)]],
      correo: ['', [Validators.required, Validators.email]]
    });
  }

  ngOnInit(): void {
    this.studentId = this.route.snapshot.paramMap.get('id') || '';
    if (this.studentId) {
      this.isEdit = true;
      this.loading = true;
      this.studentService.getById(this.studentId).pipe(
        takeUntil(this.destroy$)
      ).subscribe({
        next: (student) => {
          this.form.patchValue(student);
          this.loading = false;
        },
        error: () => {
          this.error = 'Error al cargar datos del estudiante';
          this.loading = false;
        }
      });
    }
  }

  ngOnDestroy(): void {
    this.destroy$.next();
    this.destroy$.complete();
  }

  onSubmit(): void {
    if (this.form.invalid) {
      Object.keys(this.form.controls).forEach(key => {
        this.form.get(key)?.markAsTouched();
      });
      return;
    }
    this.submitting = true;
    this.error = '';
    const data = this.form.value;

    const request = this.isEdit
      ? this.studentService.update(this.studentId, data)
      : this.studentService.create(data);

    request.pipe(takeUntil(this.destroy$)).subscribe({
      next: () => {
        this.submitting = false;
        this.router.navigate(['/estudiantes']);
      },
      error: (err) => {
        this.error = err.message || (this.isEdit
          ? 'Error al actualizar estudiante'
          : 'Error al registrar estudiante');
        this.submitting = false;
      }
    });
  }

  getFieldError(field: string): string {
    const control = this.form.get(field);
    if (!control || !control.errors || !control.touched) return '';
    if (control.errors['required']) return 'Este campo es obligatorio';
    if (control.errors['email']) return 'Ingresa un correo válido';
    if (control.errors['min']) return `Mínimo ${control.errors['min'].min}`;
    if (control.errors['max']) return `Máximo ${control.errors['max'].max}`;
    if (control.errors['maxlength']) return `Máximo ${control.errors['maxlength'].requiredLength} caracteres`;
    return 'Campo inválido';
  }
}
