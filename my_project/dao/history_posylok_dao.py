from my_project.dao.general_dao import GeneralDAO
from my_project.domain import HistoryPosylok, Posylky


class HistoryPosylokDAO(GeneralDAO):
    """DAO for HistoryPosylok table."""
    
    def __init__(self):
        super().__init__('history_posylok', 'id_history')
    
    def get_all_history(self):
        """Get all history records as domain objects."""
        rows = self.find_all()
        return [HistoryPosylok.from_row(row) for row in rows]
    
    def get_history_by_id(self, history_id):
        """Get history record by ID as domain object."""
        row = self.find_by_id(history_id)
        return HistoryPosylok.from_row(row)
    
    def create_history(self, history):
        """Create new history record."""
        values = (history.id_history, history.id_posylky,
                 history.id_viddilennia, history.status)
        return self.insert(values)
    
    def update_history(self, history_id, history):
        """Update existing history record."""
        columns = ['id_posylky', 'id_viddilennia', 'status']
        values = (history.id_posylky, history.id_viddilennia, history.status)
        return self.update(history_id, columns, values)
    
    def delete_history(self, history_id):
        """Delete history record by ID."""
        return self.delete(history_id)
    
    def get_packages_by_office(self, office_id):
        """Get all packages that passed through a specific office (M:M relationship)."""
        query = """
            SELECT p.* FROM posylky p
            INNER JOIN history_posylok h ON p.id_posylky = h.id_posylky
            WHERE h.id_viddilennia = %s
        """
        rows = self.execute_query(query, (office_id,))
        return [Posylky.from_row(row) for row in rows]
