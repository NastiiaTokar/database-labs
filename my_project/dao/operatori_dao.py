from my_project.dao.general_dao import GeneralDAO
from my_project.domain import Operatori


class OperatoriDAO(GeneralDAO):
    """DAO for Operatori table."""
    
    def __init__(self):
        super().__init__('operatori', 'id_operatori')
    
    def get_all_operatori(self):
        """Get all operators as domain objects."""
        rows = self.find_all()
        return [Operatori.from_row(row) for row in rows]
    
    def get_operatori_by_id(self, operatori_id):
        """Get operator by ID as domain object."""
        row = self.find_by_id(operatori_id)
        return Operatori.from_row(row)
    
    def create_operatori(self, operatori):
        """Create new operator."""
        values = (operatori.id_operatori, operatori.name, 
                 operatori.surname, operatori.id_viddilennia)
        return self.insert(values)
    
    def update_operatori(self, operatori_id, operatori):
        """Update existing operator."""
        columns = ['name', 'surname', 'id_viddilennia']
        values = (operatori.name, operatori.surname, operatori.id_viddilennia)
        return self.update(operatori_id, columns, values)
    
    def delete_operatori(self, operatori_id):
        """Delete operator by ID."""
        return self.delete(operatori_id)
    
    def get_by_viddilennia(self, viddilennia_id):
        """Get all operators for a specific office (M:1 relationship)."""
        query = """
            SELECT o.* FROM operatori o
            WHERE o.id_viddilennia = %s
        """
        rows = self.execute_query(query, (viddilennia_id,))
        return [Operatori.from_row(row) for row in rows]
