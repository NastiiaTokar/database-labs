from my_project.dao.dostavky_dao import DostavkyDAO


class DostavkyService:
    """Service layer for Dostavky."""
    
    def __init__(self):
        self.dao = DostavkyDAO()
    
    def get_all(self):
        """Get all deliveries."""
        deliveries = self.dao.get_all_dostavky()
        return [delivery.to_dict() for delivery in deliveries if delivery]
    
    def get_by_id(self, dostavky_id):
        """Get delivery by ID."""
        delivery = self.dao.get_dostavky_by_id(dostavky_id)
        return delivery.to_dict() if delivery else None
    
    def create(self, data):
        """Create new delivery."""
        from my_project.domain import Dostavky
        delivery = Dostavky.from_dict(data)
        self.dao.create_dostavky(delivery)
        return delivery.to_dict()
    
    def update(self, dostavky_id, data):
        """Update existing delivery."""
        from my_project.domain import Dostavky
        delivery = Dostavky.from_dict(data)
        self.dao.update_dostavky(dostavky_id, delivery)
        return self.get_by_id(dostavky_id)
    
    def delete(self, dostavky_id):
        """Delete delivery."""
        return self.dao.delete_dostavky(dostavky_id)
    
    def get_packages_by_courier(self, courier_id):
        """Get all packages delivered by a specific courier (M:M)."""
        packages = self.dao.get_packages_by_courier(courier_id)
        return [pkg.to_dict() for pkg in packages if pkg]
