from my_project.dao.general_dao import GeneralDAO
from my_project.domain import Cities


class CitiesDAO(GeneralDAO):
    """DAO for Cities table."""
    
    def __init__(self):
        super().__init__('cities', 'id_city')
    
    def get_all_cities(self):
        """Get all cities as domain objects."""
        rows = self.find_all()
        return [Cities.from_row(row) for row in rows]
    
    def get_city_by_id(self, city_id):
        """Get city by ID as domain object."""
        row = self.find_by_id(city_id)
        return Cities.from_row(row)
    
    def create_city(self, city):
        """Create new city."""
        values = (city.id_city, city.city_name, city.region)
        return self.insert(values)
    
    def update_city(self, city_id, city):
        """Update existing city."""
        columns = ['city_name', 'region']
        values = (city.city_name, city.region)
        return self.update(city_id, columns, values)
    
    def delete_city(self, city_id):
        """Delete city by ID."""
        return self.delete(city_id)
