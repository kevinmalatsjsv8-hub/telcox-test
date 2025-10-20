import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable, catchError, map, of } from 'rxjs';
import { CustomerData } from '../interface/cutomerData';

@Injectable({
  providedIn: 'root',
})
export class HttpClientCustomer {
  private readonly baseUrl: string = 'http://localhost:5000/api';

  constructor(private http: HttpClient) {}

  get(endpoint: string, customerId: number): Observable<CustomerData | string> {
    return this.http
      .get<{ success: boolean; data: CustomerData; message?: string }>(
        `${this.baseUrl}/${endpoint}/${customerId}`
      )
      .pipe(
        map((response) => {
          if (response.success) {
            return response.data;
          } else {
            return response.message || 'Failed to load customer data';
          }
        }),
        catchError((error) => {
          console.error('API Error:', error);

          return of(error.statusText);
        })
      );
  }
}
