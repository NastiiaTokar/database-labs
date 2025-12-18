from my_project.dao.general_dao import GeneralDAO
from my_project.domain import Viddilennia


class ViddilenniaDAO(GeneralDAO):
    """DAO for Viddilennia table."""
    
    def __init__(self):
        super().__init__('viddilennia', 'id_viddilennia')
    
    def get_all_viddilennia(self):
        """Get all offices as domain objects."""
        rows = self.find_all()
        return [Viddilennia.from_row(row) for row in rows]
    
    def get_viddilennia_by_id(self, viddilennia_id):
        """Get office by ID as domain object."""
        row = self.find_by_id(viddilennia_id)
        return Viddilennia.from_row(row)
    
    def create_viddilennia(self, viddilennia):
        """Create new office."""
        values = (viddilennia.id_viddilennia, viddilennia.city, 
                 viddilennia.adress, viddilennia.phone, viddilennia.id_city)
        return self.insert(values)
    
    def update_viddilennia(self, viddilennia_id, viddilennia):
        """Update existing office."""
        columns = ['city', 'adress', 'phone', 'id_city']
        values = (viddilennia.city, viddilennia.adress, 
                 viddilennia.phone, viddilennia.id_city)
        return self.update(viddilennia_id, columns, values)
    
    def delete_viddilennia(self, viddilennia_id):
        """Delete office by ID."""
        return self.delete(viddilennia_id)
    
    def get_offices_by_city(self, city_id):
        """Get all offices for a specific city (M:1 relationship)."""
        query = """
            SELECT v.* FROM viddilennia v
            WHERE v.id_city = %s
        """
        rows = self.execute_query(query, (city_id,))
        return [Viddilennia.from_row(row) for row in rows]
