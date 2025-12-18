from my_project.dao.korystuvachi_dao import KorystuvachiDAO


class KorystuvachiService:
    """Service layer for Korystuvachi."""
    
    def __init__(self):
        self.dao = KorystuvachiDAO()
    
    def get_all(self):
        """Get all users."""
        users = self.dao.get_all_korystuvachi()
        return [user.to_dict() for user in users if user]
    
    def get_by_id(self, korystuvachi_id):
        """Get user by ID."""
        user = self.dao.get_korystuvachi_by_id(korystuvachi_id)
        return user.to_dict() if user else None
    
    def create(self, data):
        """Create new user."""
        from my_project.domain import Korystuvachi
        user = Korystuvachi.from_dict(data)
        self.dao.create_korystuvachi(user)
        return user.to_dict()
    
    def update(self, korystuvachi_id, data):
        """Update existing user."""
        from my_project.domain import Korystuvachi
        user = Korystuvachi.from_dict(data)
        self.dao.update_korystuvachi(korystuvachi_id, user)
        return self.get_by_id(korystuvachi_id)
    
    def delete(self, korystuvachi_id):
        """Delete user."""
        return self.dao.delete_korystuvachi(korystuvachi_id)
