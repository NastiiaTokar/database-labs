from my_project.dao.viddilennia_dao import ViddilenniaDAO


class ViddilenniaService:
    """Service layer for Viddilennia."""
    
    def __init__(self):
        self.dao = ViddilenniaDAO()
    
    def get_all(self):
        """Get all offices."""
        offices = self.dao.get_all_viddilennia()
        return [office.to_dict() for office in offices if office]
    
    def get_by_id(self, viddilennia_id):
        """Get office by ID."""
        office = self.dao.get_viddilennia_by_id(viddilennia_id)
        return office.to_dict() if office else None
    
    def create(self, data):
        """Create new office."""
        from my_project.domain import Viddilennia
        office = Viddilennia.from_dict(data)
        self.dao.create_viddilennia(office)
        return office.to_dict()
    
    def update(self, viddilennia_id, data):
        """Update existing office."""
        from my_project.domain import Viddilennia
        office = Viddilennia.from_dict(data)
        self.dao.update_viddilennia(viddilennia_id, office)
        return self.get_by_id(viddilennia_id)
    
    def delete(self, viddilennia_id):
        """Delete office."""
        return self.dao.delete_viddilennia(viddilennia_id)
    
    def get_by_city(self, city_id):
        """Get all offices for a specific city."""
        offices = self.dao.get_offices_by_city(city_id)
        return [office.to_dict() for office in offices if office]
