"""
JSON schema validator with custom rules.
"""

import json
from typing import Any, Dict, List, Optional, Union


class ValidationError(Exception):
    """Raised when validation fails."""
    pass


class JSONValidator:
    """Validates JSON data against schemas."""
    
    def __init__(self, schema: Dict[str, Any]):
        """Initialize validator with schema."""
        self.schema = schema
    
    def validate(self, data: Any) -> bool:
        """Validate data against schema."""
        return self._validate_value(data, self.schema)
    
    def _validate_value(self, value: Any, schema: Dict[str, Any]) -> bool:
        """Validate a value against a schema definition."""
        value_type = schema.get("type")
        
        if value_type == "object":
            return self._validate_object(value, schema)
        elif value_type == "array":
            return self._validate_array(value, schema)
        elif value_type == "string":
            return self._validate_string(value, schema)
        elif value_type == "number":
            return self._validate_number(value, schema)
        elif value_type == "boolean":
            return isinstance(value, bool)
        elif value_type == "null":
            return value is None
        
        return True
    
    def _validate_object(self, value: Any, schema: Dict[str, Any]) -> bool:
        """Validate object type."""
        if not isinstance(value, dict):
            raise ValidationError(f"Expected object, got {type(value).__name__}")
        
        properties = schema.get("properties", {})
        required = schema.get("required", [])
        
        for key in required:
            if key not in value:
                raise ValidationError(f"Missing required property: {key}")
        
        for key, val in value.items():
            if key in properties:
                self._validate_value(val, properties[key])
        
        return True
    
    def _validate_array(self, value: Any, schema: Dict[str, Any]) -> bool:
        """Validate array type."""
        if not isinstance(value, list):
            raise ValidationError(f"Expected array, got {type(value).__name__}")
        
        items_schema = schema.get("items")
        if items_schema:
            for item in value:
                self._validate_value(item, items_schema)
        
        min_items = schema.get("minItems")
        if min_items is not None and len(value) < min_items:
            raise ValidationError(f"Array has fewer than {min_items} items")
        
        max_items = schema.get("maxItems")
        if max_items is not None and len(value) > max_items:
            raise ValidationError(f"Array has more than {max_items} items")
        
        return True
    
    def _validate_string(self, value: Any, schema: Dict[str, Any]) -> bool:
        """Validate string type."""
        if not isinstance(value, str):
            raise ValidationError(f"Expected string, got {type(value).__name__}")
        
        min_length = schema.get("minLength")
        if min_length is not None and len(value) < min_length:
            raise ValidationError(f"String shorter than {min_length} characters")
        
        max_length = schema.get("maxLength")
        if max_length is not None and len(value) > max_length:
            raise ValidationError(f"String longer than {max_length} characters")
        
        pattern = schema.get("pattern")
        if pattern:
            import re
            if not re.match(pattern, value):
                raise ValidationError(f"String does not match pattern: {pattern}")
        
        return True
    
    def _validate_number(self, value: Any, schema: Dict[str, Any]) -> bool:
        """Validate number type."""
        if not isinstance(value, (int, float)):
            raise ValidationError(f"Expected number, got {type(value).__name__}")
        
        minimum = schema.get("minimum")
        if minimum is not None and value < minimum:
            raise ValidationError(f"Number less than minimum: {minimum}")
        
        maximum = schema.get("maximum")
        if maximum is not None and value > maximum:
            raise ValidationError(f"Number greater than maximum: {maximum}")
        
        return True


def validate_json(data: Any, schema: Dict[str, Any]) -> bool:
    """Validate JSON data against schema."""
    validator = JSONValidator(schema)
    return validator.validate(data)
