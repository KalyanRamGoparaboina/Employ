import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface Prompt {
  id?: string;
  title: string;
  content: string;
  complexity: number;
  view_count?: number;
  created_at?: string;
  tags?: string[];
}

@Injectable({
  providedIn: 'root'
})
export class PromptService {
  private apiUrl = 'http://localhost:8000/prompts/';

  constructor(private http: HttpClient) { }

  getPrompts(tag?: string): Observable<Prompt[]> {
    const url = tag ? `${this.apiUrl}?tag=${tag}` : this.apiUrl;
    return this.http.get<Prompt[]>(url);
  }

  getPrompt(id: string): Observable<Prompt> {
    return this.http.get<Prompt>(`${this.apiUrl}${id}/`);
  }

  createPrompt(prompt: Prompt): Observable<Prompt> {
    return this.http.post<Prompt>(this.apiUrl, prompt);
  }
}
