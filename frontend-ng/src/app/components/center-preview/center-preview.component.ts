import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-center-preview',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="h-full flex flex-col gap-3">
      <div class="flex items-center justify-between bg-white rounded-xl border p-2 shadow-soft">
        <div class="flex items-center gap-2 text-sm">
          <button class="px-2 py-1 rounded hover:bg-gray-100" [class.bg-gray-100]="mode==='edit'" (click)="mode='edit'">✏️ Edit Mode</button>
          <button class="px-2 py-1 rounded hover:bg-gray-100" [class.bg-gray-100]="mode==='preview'" (click)="mode='preview'">👁️ Preview Mode</button>
          <button class="ml-3 px-2 py-1 rounded hover:bg-gray-100" (click)="grid = !grid"># Grid</button>
        </div>
        <div class="flex items-center gap-2 text-sm">
          <button class="px-2 py-1 rounded hover:bg-gray-100" (click)="setZoom(0.5)">50%</button>
          <button class="px-2 py-1 rounded hover:bg-gray-100" (click)="setZoom(1)">100%</button>
          <button class="px-2 py-1 rounded hover:bg-gray-100" (click)="setZoom(1.5)">150%</button>
          <button class="px-2 py-1 rounded hover:bg-gray-100">➖</button>
          <button class="px-2 py-1 rounded hover:bg-gray-100">➕</button>
        </div>
      </div>

      <div class="flex-1 bg-gray-50 rounded-xl border relative overflow-auto">
        <div class="absolute right-3 top-3 z-10 flex gap-2">
          <button class="px-2 py-1 rounded bg-white border shadow-soft">📱</button>
          <button class="px-2 py-1 rounded bg-white border shadow-soft">📟</button>
          <button class="px-2 py-1 rounded bg-white border shadow-soft">🖥️</button>
        </div>

        <div class="w-full h-full flex items-center justify-center p-6">
          <div class="bg-white rounded-[16px] border shadow-soft relative" style="width: 1200px; height: 800px">
            <div class="absolute inset-0 pointer-events-none" *ngIf="grid"
                style="background-size: 20px 20px; background-image: linear-gradient(to right, rgba(0,0,0,0.05) 1px, transparent 1px), linear-gradient(to bottom, rgba(0,0,0,0.05) 1px, transparent 1px);"></div>
            <div class="h-12 border-b flex items-center justify-between px-4">
              <div class="font-medium text-gray-800">{{ screenSpec?.title || 'Generated Screen' }}</div>
              <div class="text-xs text-gray-500">Zoom: {{ (zoom*100) | number:'1.0-0' }}%</div>
            </div>
            <div class="overflow-auto" [ngStyle]="themeVars()" [style.transform]="'scale(' + zoom + ')'" style="transform-origin: 0 0; width: 100%; height: calc(100% - 3rem);">
              <ng-container *ngIf="components()?.length; else empty">
                <div class="flex flex-col">
                  <ng-container *ngFor="let c of components()">
                    <ng-container *ngTemplateOutlet="componentTemplate; context: {$implicit: c}"></ng-container>
                  </ng-container>
                </div>
              </ng-container>
              <ng-template #empty>
                <div class="text-gray-500 text-sm p-6">No components to display yet. Generate a screen from the left panel.</div>
              </ng-template>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Recursive Component Template -->
    <ng-template #componentTemplate let-c>
      <ng-container [ngSwitch]="c.type">
        <!-- Navigation Component -->
        <nav *ngSwitchCase="'navigation'" 
             class="bg-white border-b shadow-sm"
             [style.width]="c.layout?.width"
             [style.padding]="c.layout?.padding"
             [style.margin]="c.layout?.margin">
          <div class="flex items-center gap-2">
            <ng-container *ngIf="c.children?.length">
              <ng-container *ngFor="let child of c.children">
                <button 
                  *ngIf="child.type === 'button'"
                  type="button" 
                  class="px-4 py-2 rounded hover:bg-gray-100 transition-colors"
                  [style.margin]="child.layout?.margin">
                  {{ child.properties?.text || 'Nav Item' }}
                </button>
              </ng-container>
            </ng-container>
            <ng-container *ngIf="!c.children?.length && c.properties?.items?.length">
              <button 
                *ngFor="let item of c.properties.items"
                type="button" 
                class="px-4 py-2 rounded hover:bg-gray-100 transition-colors">
                {{ item.text || item.label || item.name }}
              </button>
            </ng-container>
          </div>
        </nav>

        <!-- Container Component -->
        <div *ngSwitchCase="'container'" 
             class="bg-white rounded-lg"
             [style.width]="c.layout?.width"
             [style.padding]="c.layout?.padding"
             [style.margin]="c.layout?.margin">
          <ng-container *ngIf="c.children?.length">
            <div class="flex flex-col gap-4">
              <ng-container *ngFor="let child of c.children">
                <ng-container *ngTemplateOutlet="componentTemplate; context: {$implicit: child}"></ng-container>
              </ng-container>
            </div>
          </ng-container>
        </div>

        <!-- Text Component -->
        <div *ngSwitchCase="'text'" class="text-gray-800" [style.color]="varColor('--text-color')">
          {{ c.properties?.content || c.properties?.text }}
        </div>

        <!-- Card Component -->
        <div *ngSwitchCase="'card'" class="bg-white border rounded-xl shadow-soft p-4">
          <div class="text-gray-900 font-medium mb-1">{{ c.properties?.title || 'Card' }}</div>
          <div class="text-gray-600 text-sm">{{ c.properties?.content }}</div>
        </div>

        <!-- Grid Component -->
        <div *ngSwitchCase="'grid'" class="grid" [style.gridTemplateColumns]="gridColumns(c.properties?.columns)" [style.gap]="c.properties?.gap || '16px'">
          <div class="bg-white border rounded-xl shadow-soft p-4" *ngFor="let item of (c.properties?.items || [])">
            <div class="text-gray-900 font-medium">{{ item.title || item.name || 'Item' }}</div>
            <div class="text-gray-600 text-sm">{{ item.price || item.description || '' }}</div>
          </div>
        </div>

        <!-- Table Component -->
        <div *ngSwitchCase="'table'" class="bg-white border rounded-xl shadow-soft overflow-auto">
          <div class="px-4 py-2 border-b font-medium">{{ c.properties?.title || 'Table' }}</div>
          <table class="min-w-full text-sm">
            <thead class="bg-gray-50">
              <tr>
                <th class="text-left px-4 py-2" *ngFor="let col of (normalizeColumns(c.properties?.columns))">{{ col.label }}</th>
              </tr>
            </thead>
            <tbody>
              <tr class="border-t" *ngFor="let row of (c.properties?.data || [])">
                <td class="px-4 py-2" *ngFor="let col of (normalizeColumns(c.properties?.columns))">{{ row[col.field] }}</td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- Form Component -->
        <form *ngSwitchCase="'form'" class="bg-white border rounded-xl shadow-soft p-6 flex flex-col gap-4">
          <div class="text-gray-900 font-semibold text-lg" *ngIf="c.properties?.title">{{ c.properties.title }}</div>
          
          <!-- FIXED: Only render children if they exist, otherwise fall back to properties.fields -->
          <ng-container *ngIf="c.children?.length; else legacyFields">
            <ng-container *ngFor="let child of c.children">
              <ng-container [ngSwitch]="child.type">
                <!-- Input Component -->
                <div *ngSwitchCase="'input'" class="flex flex-col gap-1">
                  <label class="text-sm font-medium text-gray-700" *ngIf="child.properties?.label">
                    {{ child.properties.label }}
                    <span class="text-red-500" *ngIf="child.properties?.required">*</span>
                  </label>
                  <input 
                    class="border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-[var(--primary-color)] focus:border-transparent" 
                    [attr.type]="child.properties?.type || 'text'" 
                    [attr.placeholder]="child.properties?.placeholder"
                    [attr.required]="child.properties?.required"
                    [style.width]="child.layout?.width"
                    [style.margin]="child.layout?.margin" />
                </div>

                <!-- Button Component -->
                <button *ngSwitchCase="'button'" 
                        type="button" 
                        class="bg-[var(--primary-color)] text-white rounded-lg px-6 py-3 font-medium hover:opacity-90 transition-opacity"
                        [style.width]="child.layout?.width"
                        [style.margin]="child.layout?.margin">
                  {{ child.properties?.text || 'Submit' }}
                </button>

                <!-- Fallback for other child types -->
                <div *ngSwitchDefault>
                  <ng-container *ngTemplateOutlet="componentTemplate; context: {$implicit: child}"></ng-container>
                </div>
              </ng-container>
            </ng-container>
          </ng-container>

          <!-- Legacy: Render from properties.fields only if no children -->
          <ng-template #legacyFields>
            <ng-container *ngIf="c.properties?.fields?.length">
              <div *ngFor="let f of c.properties.fields" class="flex flex-col gap-1">
                <label class="text-sm font-medium text-gray-700">
                  {{ f.label }}
                  <span class="text-red-500" *ngIf="f.required">*</span>
                </label>
                <input 
                  class="border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-[var(--primary-color)] focus:border-transparent" 
                  [attr.type]="f.type || 'text'" 
                  [attr.placeholder]="f.placeholder || f.label"
                  [attr.required]="f.required" />
              </div>
              <button type="button" 
                      class="bg-[var(--primary-color)] text-white rounded-lg px-6 py-3 font-medium hover:opacity-90 transition-opacity">
                {{ c.properties?.submitText || 'Submit' }}
              </button>
            </ng-container>
          </ng-template>
        </form>

        <!-- Input Component (standalone) -->
        <div *ngSwitchCase="'input'" class="flex flex-col gap-1">
          <label class="text-sm font-medium text-gray-700" *ngIf="c.properties?.label">
            {{ c.properties.label }}
            <span class="text-red-500" *ngIf="c.properties?.required">*</span>
          </label>
          <input 
            class="border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-[var(--primary-color)] focus:border-transparent" 
            [attr.type]="c.properties?.type || 'text'" 
            [attr.placeholder]="c.properties?.placeholder"
            [attr.required]="c.properties?.required" />
        </div>

        <!-- Button Component (standalone) -->
        <button *ngSwitchCase="'button'" 
                type="button" 
                class="bg-[var(--primary-color)] text-white rounded-lg px-6 py-3 font-medium hover:opacity-90 transition-opacity">
          {{ c.properties?.text || 'Button' }}
        </button>

        <!-- Default/Unsupported Component -->
        <div *ngSwitchDefault class="bg-red-50 border border-red-200 rounded-xl shadow-soft p-4 text-sm text-red-600">
          <div class="font-medium">Unsupported component: {{ c.type }}</div>
          <ng-container *ngIf="c.children?.length">
            <div class="ml-4 border-l-2 border-red-300 pl-4 flex flex-col gap-2 mt-2">
              <ng-container *ngFor="let child of c.children">
                <ng-container *ngTemplateOutlet="componentTemplate; context: {$implicit: child}"></ng-container>
              </ng-container>
            </div>
          </ng-container>
        </div>
      </ng-container>
    </ng-template>
  `,
  styles: ``
})
export class CenterPreviewComponent {
  mode: 'edit' | 'preview' = 'edit';
  grid = false;
  zoom = 1;
  setZoom(v: number) { this.zoom = v; }

  @Input() screenSpec: any;

  components(): any[] {
    const spec: any = this.screenSpec as any;
    return spec && Array.isArray(spec.components) ? spec.components : [];
  }

  themeVars(): { [k: string]: string } {
    const spec: any = this.screenSpec as any;
    const theme = spec?.theme || {};
    return {
      '--primary-color': theme.primary_color || '#2563EB',
      '--secondary-color': theme.secondary_color || '#F3F4F6',
      '--accent-color': theme.accent_color || '#14B8A6',
      '--background-color': theme.background_color || '#FFFFFF',
      '--text-color': theme.text_color || '#1F2937',
      '--font-family': theme.font_family || 'Inter',
      '--border-radius': theme.border_radius || '8px',
      'background': 'var(--background-color)',
      'color': 'var(--text-color)',
      'font-family': 'var(--font-family)'
    } as any;
  }

  varColor(name: string): string {
    return `var(${name})`;
  }

  gridColumns(cols: number | undefined): string {
    const n = (!cols || cols < 1) ? 3 : cols;
    return `repeat(${n}, minmax(0, 1fr))`;
  }

  normalizeColumns(cols: any): { id: string; label: string; field: string }[] {
    const arr = Array.isArray(cols) ? cols : [];
    return arr.map((c: any) => {
      if (typeof c === 'string') {
        return { id: c, label: c, field: c };
      }
      const id = c?.id || c?.key || c?.field || c?.name || c?.label || 'col';
      const label = c?.label || c?.title || id;
      const field = c?.field || id;
      return { id, label, field };
    });
  }
}