from my_project.dao.general_dao import GeneralDAO
from my_project.domain import Korystuvachi


class KorystuvachiDAO(GeneralDAO):
    """DAO for Korystuvachi table."""
    
    def __init__(self):
        super().__init__('korystuvachi', 'id_korystuvachi')
    
    def get_all_korystuvachi(self):
        """Get all users as domain objects."""
        rows = self.find_all()
        return [Korystuvachi.from_row(row) for row in rows]
    
    def get_korystuvachi_by_id(self, korystuvachi_id):
        """Get user by ID as domain object."""
        row = self.find_by_id(korystuvachi_id)
        return Korystuvachi.from_row(row)
    
    def create_korystuvachi(self, korystuvachi):
        """Create new user."""
        values = (korystuvachi.id_korystuvachi, korystuvachi.name, 
                 korystuvachi.surname, korystuvachi.phone, korystuvachi.email)
        return self.insert(values)
    
    def update_korystuvachi(self, korystuvachi_id, korystuvachi):
        """Update existing user."""
        columns = ['name', 'surname', 'phone', 'email']
        values = (korystuvachi.name, korystuvachi.surname, 
                 korystuvachi.phone, korystuvachi.email)
        return self.update(korystuvachi_id, columns, values)
    
    def delete_korystuvachi(self, korystuvachi_id):
        """Delete user by ID."""
        return self.delete(korystuvachi_id)
