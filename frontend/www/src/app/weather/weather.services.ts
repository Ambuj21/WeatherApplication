import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { environment } from '../core/environments/environments';

@Injectable({
  providedIn: 'root'
})
export class WeatherService {

  private apiCityUrl = environment.apiCityUrl;

  constructor(private http: HttpClient) {}

  getCityDetails(city: string): Observable<any> {
    return this.http.get(`${this.apiCityUrl}?q=${city}&format=json`);
  }
}
