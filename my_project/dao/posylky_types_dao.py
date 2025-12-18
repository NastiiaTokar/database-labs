from my_project.dao.general_dao import GeneralDAO
from my_project.domain import PosylkyTypes


class PosylkyTypesDAO(GeneralDAO):
    """DAO for PosylkyTypes table."""
    
    def __init__(self):
        super().__init__('posylky_types', 'id_type')
    
    def get_all_types(self):
        """Get all package types as domain objects."""
        rows = self.find_all()
        return [PosylkyTypes.from_row(row) for row in rows]
    
    def get_type_by_id(self, type_id):
        """Get package type by ID as domain object."""
        row = self.find_by_id(type_id)
        return PosylkyTypes.from_row(row)
    
    def create_type(self, posylky_type):
        """Create new package type."""
        values = (posylky_type.id_type, posylky_type.type_name)
        return self.insert(values)
    
    def update_type(self, type_id, posylky_type):
        """Update existing package type."""
        columns = ['type_name']
        values = (posylky_type.type_name,)
        return self.update(type_id, columns, values)
    
    def delete_type(self, type_id):
        """Delete package type by ID."""
        return self.delete(type_id)
