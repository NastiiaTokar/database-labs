from my_project.dao.general_dao import GeneralDAO
from my_project.domain import Platezhi


class PlatezhiDAO(GeneralDAO):
    """DAO for Platezhi table."""
    
    def __init__(self):
        super().__init__('platezhi', 'id_oplata')
    
    def get_all_platezhi(self):
        """Get all payments as domain objects."""
        rows = self.find_all()
        return [Platezhi.from_row(row) for row in rows]
    
    def get_platezhi_by_id(self, platezhi_id):
        """Get payment by ID as domain object."""
        row = self.find_by_id(platezhi_id)
        return Platezhi.from_row(row)
    
    def create_platezhi(self, platezhi):
        """Create new payment."""
        values = (platezhi.id_oplata, platezhi.id_posylky, platezhi.suma,
                 platezhi.data_platizhu, platezhi.sposib_oplaty)
        return self.insert(values)
    
    def update_platezhi(self, platezhi_id, platezhi):
        """Update existing payment."""
        columns = ['id_posylky', 'suma', 'data_platizhu', 'sposib_oplaty']
        values = (platezhi.id_posylky, platezhi.suma, 
                 platezhi.data_platizhu, platezhi.sposib_oplaty)
        return self.update(platezhi_id, columns, values)
    
    def delete_platezhi(self, platezhi_id):
        """Delete payment by ID."""
        return self.delete(platezhi_id)
