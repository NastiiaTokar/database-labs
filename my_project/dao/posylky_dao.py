from my_project.dao.general_dao import GeneralDAO
from my_project.domain import Posylky


class PosylkyDAO(GeneralDAO):
    """DAO for Posylky table."""
    
    def __init__(self):
        super().__init__('posylky', 'id_posylky')
    
    def get_all_posylky(self):
        """Get all packages as domain objects."""
        rows = self.find_all()
        return [Posylky.from_row(row) for row in rows]
    
    def get_posylky_by_id(self, posylky_id):
        """Get package by ID as domain object."""
        row = self.find_by_id(posylky_id)
        return Posylky.from_row(row)
    
    def create_posylky(self, posylky):
        """Create new package."""
        values = (posylky.id_posylky, posylky.description, posylky.weight,
                 posylky.status, posylky.id_vidpravnyka, posylky.id_otrymuvacha,
                 posylky.id_type)
        return self.insert(values)
    
    def update_posylky(self, posylky_id, posylky):
        """Update existing package."""
        columns = ['description', 'weight', 'status', 'id_vidpravnyka', 
                  'id_otrymuvacha', 'id_type']
        values = (posylky.description, posylky.weight, posylky.status,
                 posylky.id_vidpravnyka, posylky.id_otrymuvacha, posylky.id_type)
        return self.update(posylky_id, columns, values)
    
    def delete_posylky(self, posylky_id):
        """Delete package by ID."""
        return self.delete(posylky_id)
    
    def get_by_sender(self, sender_id):
        """Get all packages sent by a specific user (M:1 relationship)."""
        query = """
            SELECT p.* FROM posylky p
            WHERE p.id_vidpravnyka = %s
        """
        rows = self.execute_query(query, (sender_id,))
        return [Posylky.from_row(row) for row in rows]
    
    def get_by_receiver(self, receiver_id):
        """Get all packages for a specific receiver (M:1 relationship)."""
        query = """
            SELECT p.* FROM posylky p
            WHERE p.id_otrymuvacha = %s
        """
        rows = self.execute_query(query, (receiver_id,))
        return [Posylky.from_row(row) for row in rows]
    
    def get_by_type(self, type_id):
        """Get all packages of a specific type (M:1 relationship)."""
        query = """
            SELECT p.* FROM posylky p
            WHERE p.id_type = %s
        """
        rows = self.execute_query(query, (type_id,))
        return [Posylky.from_row(row) for row in rows]
