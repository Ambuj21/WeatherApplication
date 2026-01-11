import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { WeatherService } from './weather.services';
import { CacheEntry } from '../core/models/cache.model';

@Component({
  imports: [CommonModule, FormsModule],
  templateUrl: './weather.html',
  styleUrl: './weather.css',
})

export class Weather {

  city: string = '';
  loading = false;
  error = '';
  weather: any = null;
  cityDetails: Location | any = null;
  constructor(private weatherService: WeatherService) {}

  private cache = new Map<string, CacheEntry>();
  private cacheDuration = 30 * 60 * 1000; // 30 minutes

  onSubmit() {
    if (!this.city.trim()) {
      this.error = 'City name is required';
      return;
    }
    this.error = '';

    if (this.cache.has(this.city)) {
      const cachedEntry = this.cache.get(this.city)!;
      const now = Date.now(); 
      if (now < cachedEntry.expiry) {
        this.cityDetails = cachedEntry.data[0];
      } else {
        this.cache.delete(this.city);
      }
    } 

    this.weatherService.getCityDetails(this.city).subscribe({
      next: (res) => {
        this.cityDetails = res[0];
        const expiry = Date.now() + this.cacheDuration;
        this.cache.set(this.city, { data: res, expiry });
      },
      error: () => {
        this.error = 'Failed to fetch weather data';
      }
    });
  }
}

