import { Injectable } from '@angular/core';
import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { Observable, throwError } from 'rxjs';
import { timeout, catchError } from 'rxjs/operators';
import { Student } from '../models/student.model';
import { environment } from '../../environments/environment';

@Injectable({
  providedIn: 'root'
})
export class StudentService {
  private apiUrl = `${environment.apiUrl}/api/students/`;

  constructor(private http: HttpClient) {}

  private handleError(error: HttpErrorResponse) {
    let msg = 'Error de conexión con el servidor';
    if (error.status === 0) {
      msg = 'No se puede conectar con el servidor. Verifica que el backend esté ejecutándose.';
    } else if (error.status === 404) {
      msg = 'Recurso no encontrado';
    } else if (error.status >= 500) {
      msg = 'Error interno del servidor';
    } else if (error.error?.detail) {
      msg = error.error.detail;
    }
    console.error('[StudentService]', error);
    return throwError(() => new Error(msg));
  }

  getAll(): Observable<Student[]> {
    return this.http.get<Student[]>(this.apiUrl).pipe(
      timeout(30000),
      catchError(this.handleError)
    );
  }

  getById(id: string): Observable<Student> {
    return this.http.get<Student>(`${this.apiUrl}${id}`).pipe(
      timeout(15000),
      catchError(this.handleError)
    );
  }

  create(student: Student): Observable<any> {
    return this.http.post(this.apiUrl, student).pipe(
      timeout(15000),
      catchError(this.handleError)
    );
  }

  update(id: string, student: Partial<Student>): Observable<any> {
    return this.http.put(`${this.apiUrl}${id}`, student).pipe(
      timeout(15000),
      catchError(this.handleError)
    );
  }

  delete(id: string): Observable<any> {
    return this.http.delete(`${this.apiUrl}${id}`).pipe(
      timeout(15000),
      catchError(this.handleError)
    );
  }
}
