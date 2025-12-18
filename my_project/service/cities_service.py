from my_project.dao.cities_dao import CitiesDAO


class CitiesService:
    """Service layer for Cities."""
    
    def __init__(self):
        self.dao = CitiesDAO()
    
    def get_all(self):
        """Get all cities."""
        cities = self.dao.get_all_cities()
        return [city.to_dict() for city in cities if city]
    
    def get_by_id(self, city_id):
        """Get city by ID."""
        city = self.dao.get_city_by_id(city_id)
        return city.to_dict() if city else None
    
    def create(self, data):
        """Create new city."""
        from my_project.domain import Cities
        city = Cities.from_dict(data)
        self.dao.create_city(city)
        return city.to_dict()
    
    def update(self, city_id, data):
        """Update existing city."""
        from my_project.domain import Cities
        city = Cities.from_dict(data)
        self.dao.update_city(city_id, city)
        return self.get_by_id(city_id)
    
    def delete(self, city_id):
        """Delete city."""
        return self.dao.delete_city(city_id)
