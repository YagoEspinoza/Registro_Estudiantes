import { Component, OnInit, OnDestroy } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { Subject } from 'rxjs';
import { takeUntil, finalize } from 'rxjs/operators';
import { StudentService } from '../../services/student.service';
import { Student } from '../../models/student.model';

@Component({
  selector: 'app-student-list',
  standalone: true,
  imports: [CommonModule, RouterModule, FormsModule],
  templateUrl: './student-list.component.html',
  styleUrls: ['./student-list.component.css']
})
export class StudentListComponent implements OnInit, OnDestroy {
  students: Student[] = [];
  filteredStudents: Student[] = [];
  loading = true;
  error = '';
  searchTerm = '';
  deleteTarget: Student | null = null;
  private destroy$ = new Subject<void>();

  constructor(private studentService: StudentService) {}

  ngOnInit(): void {
    this.loadStudents();
  }

  ngOnDestroy(): void {
    this.destroy$.next();
    this.destroy$.complete();
  }

  loadStudents(): void {
    this.loading = true;
    this.error = '';
    this.studentService.getAll().pipe(
      takeUntil(this.destroy$),
      finalize(() => {
        this.loading = false;
      })
    ).subscribe({
      next: (data) => {
        this.students = data;
        this.applyFilter();
      },
      error: (err) => {
        console.error('[StudentList] Error loading students:', err);
        this.error = err.message || 'Error al cargar los estudiantes';
      }
    });
  }

  applyFilter(): void {
    const term = this.searchTerm.toLowerCase().trim();
    if (!term) {
      this.filteredStudents = this.students;
      return;
    }
    this.filteredStudents = this.students.filter(s =>
      s.nombre.toLowerCase().includes(term) ||
      s.apellido.toLowerCase().includes(term) ||
      s.carrera.toLowerCase().includes(term) ||
      s.correo.toLowerCase().includes(term)
    );
  }

  confirmDelete(student: Student): void {
    this.deleteTarget = student;
  }

  cancelDelete(): void {
    this.deleteTarget = null;
  }

  executeDelete(): void {
    if (!this.deleteTarget?.id) return;
    const id = this.deleteTarget.id;
    this.deleteTarget = null;
    this.studentService.delete(id).pipe(
      takeUntil(this.destroy$),
      finalize(() => {
        this.loading = false;
      })
    ).subscribe({
      next: () => this.loadStudents(),
      error: (err) => {
        console.error('[StudentList] Error deleting student:', err);
        this.error = err.message || 'Error al eliminar el estudiante';
      }
    });
  }
}
