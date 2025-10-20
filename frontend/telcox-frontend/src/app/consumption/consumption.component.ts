import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClientCustomer } from '../service/httpCustomer';

interface CustomerData {
  name: string;
  balance: number;
  data_consumption: number;
  minutes_consumption: number;
}

@Component({
  selector: 'app-consumption',
  imports: [CommonModule],
  templateUrl: './consumption.component.html',
  styleUrl: './consumption.component.css',
})
export class ConsumptionComponent implements OnInit {
  customerData: CustomerData | null = null;
  loading = false;
  error: string | null = null;
  customerId = 1; // Default customer ID for demo

  constructor(private http: HttpClientCustomer) {}

  ngOnInit() {
    this.loadCustomerData();
  }

  loadCustomerData() {
    this.loading = true;
    this.error = null;

    this.http.get('customer', this.customerId).subscribe({
      next: (response) => {
        this.loading = false;
        if (typeof response === 'string') {
          this.error = response;
          return;
        }
        this.customerData = response;
      },
      error: (err) => {
        this.loading = false;
        this.error = 'Error connecting to the server. Please try again.';
        console.error('API Error:', err);
      },
    });
  }

  refreshData() {
    this.loadCustomerData();
  }

  onCustomerIdChange(event: any) {
    this.customerId = parseInt(event.target.value) || 1;
  }
}
