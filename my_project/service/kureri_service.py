from my_project.dao.kureri_dao import KureriDAO


class KureriService:
    """Service layer for Kureri."""
    
    def __init__(self):
        self.dao = KureriDAO()
    
    def get_all(self):
        """Get all couriers."""
        couriers = self.dao.get_all_kureri()
        return [courier.to_dict() for courier in couriers if courier]
    
    def get_by_id(self, kureri_id):
        """Get courier by ID."""
        courier = self.dao.get_kureri_by_id(kureri_id)
        return courier.to_dict() if courier else None
    
    def create(self, data):
        """Create new courier."""
        from my_project.domain import Kureri
        courier = Kureri.from_dict(data)
        self.dao.create_kureri(courier)
        return courier.to_dict()
    
    def update(self, kureri_id, data):
        """Update existing courier."""
        from my_project.domain import Kureri
        courier = Kureri.from_dict(data)
        self.dao.update_kureri(kureri_id, courier)
        return self.get_by_id(kureri_id)
    
    def delete(self, kureri_id):
        """Delete courier."""
        return self.dao.delete_kureri(kureri_id)
