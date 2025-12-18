from my_project.dao.posylky_types_dao import PosylkyTypesDAO


class PosylkyTypesService:
    """Service layer for PosylkyTypes."""
    
    def __init__(self):
        self.dao = PosylkyTypesDAO()
    
    def get_all(self):
        """Get all package types."""
        types = self.dao.get_all_types()
        return [t.to_dict() for t in types if t]
    
    def get_by_id(self, type_id):
        """Get package type by ID."""
        t = self.dao.get_type_by_id(type_id)
        return t.to_dict() if t else None
    
    def create(self, data):
        """Create new package type."""
        from my_project.domain import PosylkyTypes
        t = PosylkyTypes.from_dict(data)
        self.dao.create_type(t)
        return t.to_dict()
    
    def update(self, type_id, data):
        """Update existing package type."""
        from my_project.domain import PosylkyTypes
        t = PosylkyTypes.from_dict(data)
        self.dao.update_type(type_id, t)
        return self.get_by_id(type_id)
    
    def delete(self, type_id):
        """Delete package type."""
        return self.dao.delete_type(type_id)
