from typing import List, Dict, Any
from models.screen_spec import ScreenSpecification, UIComponent, ComponentType, Theme
import json

class ComponentGenerator:
    def __init__(self):
        self.component_templates = self._load_component_templates()
    
    async def generate_components(self, screen_spec: ScreenSpecification) -> List[Dict[str, Any]]:
        """
        Convert screen specification to Angular components
        """
        components = []
        
        for component in screen_spec.components:
            print("\n--------------------------------")
            print("component = ", component)
            print("--------------------------------\n")
            print("screen_spec.theme = ", screen_spec.theme)
            print("--------------------------------\n")
            angular_component = await self._generate_single_component(component, screen_spec.theme)
            components.append(angular_component)
        
        return components
    
    async def _generate_single_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular component for a single UI component"""
        
        component_type = component.type.value
        
        if component_type == "form":
            return self._generate_form_component(component, theme)
        elif component_type == "table":
            return self._generate_table_component(component, theme)
        elif component_type == "button":
            return self._generate_button_component(component, theme)
        elif component_type == "input":
            return self._generate_input_component(component, theme)
        elif component_type == "navigation":
            return self._generate_navigation_component(component, theme)
        elif component_type == "dashboard":
            return self._generate_dashboard_component(component, theme)
        elif component_type == "card":
            return self._generate_card_component(component, theme)
        elif component_type == "grid":
            return self._generate_grid_component(component, theme)
        elif component_type == "container":
            return self._generate_container_component(component, theme)
        elif component_type == "image":
            return self._generate_image_component(component, theme)
        elif component_type == "text":
            return self._generate_text_component(component, theme)
        else:
            return self._generate_generic_component(component, theme)
    
    def _generate_form_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular form component with Reactive Forms"""
        form_fields = []
        
        # Extract form fields from properties
        fields = component.properties.get('fields', [])
        for field in fields:
            form_fields.append({
                "type": field.get('type', 'text'),
                "name": field.get('name', 'field'),
                "label": field.get('label', 'Field'),
                "placeholder": field.get('placeholder', ''),
                "required": field.get('required', False),
                "options": field.get('options', []),
                "validators": self._get_validators(field)
            })
        
        return {
            "id": component.id,
            "type": "form",
            "component": "FormComponent",
            "selector": f"app-form-{component.id}",
            "props": {
                "fields": form_fields,
                "title": component.properties.get('title', 'Form'),
                "submitText": component.properties.get('submitText', 'Submit'),
                "formGroupName": f"{component.id}Form",
                "theme": self._theme_to_css(theme)
            },
            "bindings": {
                "formGroup": f"{component.id}Form",
                "submitHandler": "onSubmit"
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_table_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular table component (can use Angular Material or PrimeNG)"""
        columns = component.properties.get('columns', [])
        # Normalize columns: allow ["name", ...] or [{id,label}, ...]
        column_defs = []
        normalized_columns = []
        for col in columns:
            if isinstance(col, str):
                column_defs.append({"id": col, "label": col, "field": col})
                normalized_columns.append(col)
            elif isinstance(col, dict):
                cid = col.get('id') or col.get('key') or col.get('field') or col.get('name') or col.get('label') or 'col'
                label = col.get('label') or col.get('title') or cid
                column_defs.append({"id": cid, "label": label, "field": cid})
                normalized_columns.append(cid)
            else:
                # Fallback to string representation
                s = str(col)
                column_defs.append({"id": s, "label": s, "field": s})
                normalized_columns.append(s)
        
        data = component.properties.get('data', [])
        
        return {
            "id": component.id,
            "type": "table",
            "component": "DataTableComponent",
            "selector": f"app-data-table-{component.id}",
            "props": {
                "columns": normalized_columns,
                "columnDefs": column_defs,
                "dataSource": data,
                "title": component.properties.get('title', 'Data Table'),
                "searchable": component.properties.get('searchable', True),
                "sortable": component.properties.get('sortable', True),
                "pagination": component.properties.get('pagination', True),
                "pageSize": component.properties.get('pageSize', 10),
                "pageSizeOptions": [5, 10, 25, 50],
                "theme": self._theme_to_css(theme)
            },
            "bindings": {
                "dataSource": "dataSource",
                "displayedColumns": "displayedColumns"
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_button_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular button component"""
        return {
            "id": component.id,
            "type": "button",
            "component": "ButtonComponent",
            "selector": f"app-button-{component.id}",
            "props": {
                "text": component.properties.get('text', 'Button'),
                "variant": component.properties.get('variant', 'primary'),
                "size": component.properties.get('size', 'medium'),
                "disabled": component.properties.get('disabled', False),
                "type": component.properties.get('buttonType', 'button'),
                "theme": self._theme_to_css(theme)
            },
            "bindings": {
                "click": "onClick",
                "disabled": "isDisabled"
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_input_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular input component with FormControl"""
        return {
            "id": component.id,
            "type": "input",
            "component": "InputComponent",
            "selector": f"app-input-{component.id}",
            "props": {
                "type": component.properties.get('type', 'text'),
                "name": component.properties.get('name', 'input'),
                "label": component.properties.get('label', 'Input'),
                "placeholder": component.properties.get('placeholder', ''),
                "required": component.properties.get('required', False),
                "value": component.properties.get('value', ''),
                "formControlName": component.properties.get('name', component.id),
                "theme": self._theme_to_css(theme)
            },
            "bindings": {
                "formControl": component.properties.get('name', component.id),
                "ngModel": "value",
                "change": "onChange"
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_navigation_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular navigation component with RouterLink"""
        items = component.properties.get('items', [])
        # Normalize nav items: allow ["Home", ...] or [{label, path}, ...]
        normalized_items = []
        for it in items:
            if isinstance(it, str):
                normalized_items.append({
                    "label": it, 
                    "path": "/",
                    "routerLink": "/"
                })
            elif isinstance(it, dict):
                path = it.get('path') or it.get('href') or it.get('routerLink') or '/'
                normalized_items.append({
                    "label": it.get('label') or it.get('text') or it.get('title') or 'Item',
                    "path": path,
                    "routerLink": path,
                    "icon": it.get('icon', '')
                })
            else:
                normalized_items.append({
                    "label": str(it), 
                    "path": "/",
                    "routerLink": "/"
                })
        
        return {
            "id": component.id,
            "type": "navigation",
            "component": "NavigationComponent",
            "selector": f"app-navigation-{component.id}",
            "props": {
                "items": normalized_items,
                "title": component.properties.get('title', 'Navigation'),
                "variant": component.properties.get('variant', 'horizontal'),
                "theme": self._theme_to_css(theme)
            },
            "bindings": {
                "routerLinkActive": "active"
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_dashboard_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular dashboard component"""
        widgets = component.properties.get('widgets', [])
        
        return {
            "id": component.id,
            "type": "dashboard",
            "component": "DashboardComponent",
            "selector": f"app-dashboard-{component.id}",
            "props": {
                "widgets": widgets,
                "title": component.properties.get('title', 'Dashboard'),
                "layout": component.properties.get('layout', 'grid'),
                "theme": self._theme_to_css(theme)
            },
            "bindings": {
                "widgets": "widgetsData"
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_card_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular card component"""
        return {
            "id": component.id,
            "type": "card",
            "component": "CardComponent",
            "selector": f"app-card-{component.id}",
            "props": {
                "title": component.properties.get('title', 'Card'),
                "content": component.properties.get('content', ''),
                "image": component.properties.get('image', ''),
                "actions": component.properties.get('actions', []),
                "theme": self._theme_to_css(theme)
            },
            "bindings": {
                "title": "cardTitle",
                "content": "cardContent"
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_grid_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular grid component with *ngFor"""
        return {
            "id": component.id,
            "type": "grid",
            "component": "GridComponent",
            "selector": f"app-grid-{component.id}",
            "props": {
                "columns": component.properties.get('columns', 3),
                "items": component.properties.get('items', []),
                "gap": component.properties.get('gap', '16px'),
                "theme": self._theme_to_css(theme)
            },
            "bindings": {
                "items": "gridItems",
                "ngFor": "*ngFor=\"let item of gridItems\""
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }

    def _generate_container_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular container component"""
        return {
            "id": component.id,
            "type": "container",
            "component": "ContainerComponent",
            "selector": f"app-container-{component.id}",
            "props": {
                "theme": self._theme_to_css(theme)
            },
            "bindings": {
                "class": "containerClass"
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }

    def _generate_image_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular image component"""
        return {
            "id": component.id,
            "type": "image",
            "component": "ImageComponent",
            "selector": f"app-image-{component.id}",
            "props": {
                "src": component.properties.get('src') or component.properties.get('image', ''),
                "alt": component.properties.get('alt', ''),
                "width": component.properties.get('width', 'auto'),
                "height": component.properties.get('height', 'auto'),
                "theme": self._theme_to_css(theme)
            },
            "bindings": {
                "src": "imageSrc",
                "alt": "imageAlt"
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }

    def _generate_text_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate Angular text component"""
        return {
            "id": component.id,
            "type": "text",
            "component": "TextComponent",
            "selector": f"app-text-{component.id}",
            "props": {
                "content": component.properties.get('content') or component.properties.get('text', ''),
                "variant": component.properties.get('variant', 'body'),
                "theme": self._theme_to_css(theme)
            },
            "bindings": {
                "innerText": "textContent"
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_generic_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate generic Angular component fallback"""
        return {
            "id": component.id,
            "type": component.type.value,
            "component": "GenericComponent",
            "selector": f"app-generic-{component.id}",
            "props": {
                "content": component.properties.get('content', 'Generic Component'),
                "theme": self._theme_to_css(theme)
            },
            "bindings": {},
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _get_validators(self, field: Dict[str, Any]) -> List[str]:
        """Get Angular validators based on field properties"""
        validators = []
        
        if field.get('required', False):
            validators.append('Validators.required')
        
        field_type = field.get('type', 'text')
        if field_type == 'email':
            validators.append('Validators.email')
        elif field_type == 'number':
            validators.append('Validators.pattern(/^[0-9]+$/)')
        
        if 'minLength' in field:
            validators.append(f"Validators.minLength({field['minLength']})")
        
        if 'maxLength' in field:
            validators.append(f"Validators.maxLength({field['maxLength']})")
        
        if 'min' in field:
            validators.append(f"Validators.min({field['min']})")
        
        if 'max' in field:
            validators.append(f"Validators.max({field['max']})")
        
        return validators
    
    def _theme_to_css(self, theme: Theme) -> Dict[str, str]:
        """Convert theme object to CSS variables (same for Angular)"""
        return {
            "--primary-color": theme.primary_color,
            "--secondary-color": theme.secondary_color,
            "--accent-color": theme.accent_color,
            "--background-color": theme.background_color,
            "--text-color": theme.text_color,
            "--font-family": theme.font_family,
            "--border-radius": theme.border_radius
        }
    
    def _load_component_templates(self) -> Dict[str, Any]:
        """Load component templates for Angular"""
        return {
            "form": {
                "template": "angular_form_template",
                "default_props": {
                    "formGroup": "FormGroup",
                    "imports": ["ReactiveFormsModule"]
                }
            },
            "table": {
                "template": "angular_table_template", 
                "default_props": {
                    "imports": ["MatTableModule", "MatPaginatorModule", "MatSortModule"]
                }
            },
            "input": {
                "template": "angular_input_template",
                "default_props": {
                    "imports": ["ReactiveFormsModule", "FormsModule"]
                }
            },
            "navigation": {
                "template": "angular_navigation_template",
                "default_props": {
                    "imports": ["RouterModule"]
                }
            }
        }
