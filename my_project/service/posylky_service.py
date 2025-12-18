from my_project.dao.posylky_dao import PosylkyDAO


class PosylkyService:
    """Service layer for Posylky."""
    
    def __init__(self):
        self.dao = PosylkyDAO()
    
    def get_all(self):
        """Get all packages."""
        packages = self.dao.get_all_posylky()
        return [pkg.to_dict() for pkg in packages if pkg]
    
    def get_by_id(self, posylky_id):
        """Get package by ID."""
        pkg = self.dao.get_posylky_by_id(posylky_id)
        return pkg.to_dict() if pkg else None
    
    def create(self, data):
        """Create new package."""
        from my_project.domain import Posylky
        pkg = Posylky.from_dict(data)
        self.dao.create_posylky(pkg)
        return pkg.to_dict()
    
    def update(self, posylky_id, data):
        """Update existing package."""
        from my_project.domain import Posylky
        pkg = Posylky.from_dict(data)
        self.dao.update_posylky(posylky_id, pkg)
        return self.get_by_id(posylky_id)
    
    def delete(self, posylky_id):
        """Delete package."""
        return self.dao.delete_posylky(posylky_id)
    
    def get_by_sender(self, sender_id):
        """Get all packages sent by a specific user."""
        packages = self.dao.get_by_sender(sender_id)
        return [pkg.to_dict() for pkg in packages if pkg]
    
    def get_by_receiver(self, receiver_id):
        """Get all packages for a specific receiver."""
        packages = self.dao.get_by_receiver(receiver_id)
        return [pkg.to_dict() for pkg in packages if pkg]
    
    def get_by_type(self, type_id):
        """Get all packages of a specific type."""
        packages = self.dao.get_by_type(type_id)
        return [pkg.to_dict() for pkg in packages if pkg]
