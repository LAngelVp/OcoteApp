import {
  HttpClient,
  HttpErrorResponse,
  HttpParams,
} from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { firstValueFrom, fromEvent, takeUntil } from 'rxjs';

export type Row = Record<string, unknown>;
export interface Page {
  items: Row[];
  next_cursor?: string | null;
}
export const text = (row: Row, key: string): string => String(row[key] ?? '');
export const version = (row: Row): number => Number(row['version']);

@Injectable({ providedIn: 'root' })
export class Api {
  private readonly http = inject(HttpClient);
  get<T = Row>(
    path: string,
    query: Record<string, string> = {},
    signal?: AbortSignal,
  ): Promise<T> {
    if (signal?.aborted)
      return Promise.reject(
        new DOMException('Request cancelled', 'AbortError'),
      );
    const request = this.http.get<T>('/api/v1' + path, {
      params: new HttpParams({ fromObject: query }),
    });
    return firstValueFrom(
      signal ? request.pipe(takeUntil(fromEvent(signal, 'abort'))) : request,
    );
  }
  async all(path: string, query: Record<string, string> = {}): Promise<Row[]> {
    const rows: Row[] = [],
      seen = new Set<string>();
    let cursor = '';
    do {
      const page = await this.get<Page>(path, {
        ...query,
        limit: '5',
        ...(cursor ? { cursor } : {}),
      });
      rows.push(...page.items);
      cursor = page.next_cursor ?? '';
      if (rows.length > 1000 || (rows.length === 1000 && cursor))
        throw new Error(
          'El catalogo supera 1000 filas; usa filtros y paginacion',
        );
      if (cursor && seen.has(cursor)) throw new Error('Invalid pagination');
      seen.add(cursor);
    } while (cursor);
    return rows;
  }
  command<T = Row>(
    path: string,
    body: Row,
    method: 'POST' | 'PATCH' | 'PUT' = 'POST',
    signal?: AbortSignal,
  ): Promise<T> {
    if (signal?.aborted)
      return Promise.reject(
        new DOMException('Request cancelled', 'AbortError'),
      );
    const request = this.http.request<T>(method, '/api/v1' + path, { body });
    return firstValueFrom(
      signal ? request.pipe(takeUntil(fromEvent(signal, 'abort'))) : request,
    );
  }
  upload(task: Row, file: File): Promise<Row> {
    return firstValueFrom(
      this.http.post<Row>(
        '/api/v1/tasks/' + encodeURIComponent(text(task, 'id')) + '/evidence',
        file,
        {
          params: { expected_version: String(version(task)) },
          headers: {
            'Content-Type': file.type,
            'X-File-Name': encodeURIComponent(file.name),
          },
        },
      ),
    );
  }
  download(identity: string): Promise<Blob> {
    return firstValueFrom(
      this.http.get(
        '/api/v1/evidence/' + encodeURIComponent(identity) + '/content',
        { responseType: 'blob' },
      ),
    );
  }
  replaceEvidence(task: Row, evidence: Row, file: File, reason: string): Promise<Row> {
    return firstValueFrom(this.http.post<Row>('/api/v1/evidence/' + encodeURIComponent(text(evidence,'id')) + '/replacement',file,{
      params:{expected_version:String(version(task))},
      headers:{'Content-Type':file.type,'X-File-Name':encodeURIComponent(file.name),'X-Evidence-Reason':encodeURIComponent(reason)},
    }));
  }
  logo(identity: string): Promise<Blob> {
    return firstValueFrom(
      this.http.get('/api/v1/branding/logo/' + encodeURIComponent(identity), {
        responseType: 'blob',
      }),
    );
  }
  async exportFile(path: string, body: Row): Promise<Blob> {
    return this.binary(path, 'POST', body);
  }
  async reportFile(identity: string): Promise<Blob> {
    return this.binary(
      '/executive-reports/' + encodeURIComponent(identity) + '/content',
      'GET',
    );
  }
  private async binary(
    path: string,
    method: 'GET' | 'POST',
    body?: Row,
  ): Promise<Blob> {
    try {
      return await firstValueFrom(
        this.http.request(method, '/api/v1' + path, {
          body,
          responseType: 'blob',
        }),
      );
    } catch (error) {
      if (error instanceof HttpErrorResponse && error.error instanceof Blob) {
        let payload: unknown;
        try {
          payload = JSON.parse(await error.error.text());
        } catch {
          throw error;
        }
        throw new HttpErrorResponse({
          error: payload,
          headers: error.headers,
          status: error.status,
          statusText: error.statusText,
          url: error.url ?? undefined,
        });
      }
      throw error;
    }
  }
}
