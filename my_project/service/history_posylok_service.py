from my_project.dao.history_posylok_dao import HistoryPosylokDAO


class HistoryPosylokService:
    """Service layer for HistoryPosylok."""
    
    def __init__(self):
        self.dao = HistoryPosylokDAO()
    
    def get_all(self):
        """Get all history records."""
        history = self.dao.get_all_history()
        return [h.to_dict() for h in history if h]
    
    def get_by_id(self, history_id):
        """Get history record by ID."""
        h = self.dao.get_history_by_id(history_id)
        return h.to_dict() if h else None
    
    def create(self, data):
        """Create new history record."""
        from my_project.domain import HistoryPosylok
        h = HistoryPosylok.from_dict(data)
        self.dao.create_history(h)
        return h.to_dict()
    
    def update(self, history_id, data):
        """Update existing history record."""
        from my_project.domain import HistoryPosylok
        h = HistoryPosylok.from_dict(data)
        self.dao.update_history(history_id, h)
        return self.get_by_id(history_id)
    
    def delete(self, history_id):
        """Delete history record."""
        return self.dao.delete_history(history_id)
    
    def get_packages_by_office(self, office_id):
        """Get all packages that passed through a specific office (M:M)."""
        packages = self.dao.get_packages_by_office(office_id)
        return [pkg.to_dict() for pkg in packages if pkg]
