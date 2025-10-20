import { Component, OnInit } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { HttpClientModule } from '@angular/common/http';
import { CommonModule } from '@angular/common';
import { ConsumptionComponent } from './consumption/consumption.component';
import { HttpClientCustomer } from './service/httpCustomer';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, HttpClientModule, CommonModule, ConsumptionComponent],
  providers: [HttpClientCustomer],
  templateUrl: './app.component.html',
  styleUrl: './app.component.css',
})
export class AppComponent implements OnInit {
  title = 'TelcoX - Customer Portal';

  ngOnInit() {
    // Initialize any app-wide logic here
  }
}
