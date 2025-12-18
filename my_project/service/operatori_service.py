from my_project.dao.operatori_dao import OperatoriDAO


class OperatoriService:
    """Service layer for Operatori."""
    
    def __init__(self):
        self.dao = OperatoriDAO()
    
    def get_all(self):
        """Get all operators."""
        operators = self.dao.get_all_operatori()
        return [op.to_dict() for op in operators if op]
    
    def get_by_id(self, operatori_id):
        """Get operator by ID."""
        op = self.dao.get_operatori_by_id(operatori_id)
        return op.to_dict() if op else None
    
    def create(self, data):
        """Create new operator."""
        from my_project.domain import Operatori
        op = Operatori.from_dict(data)
        self.dao.create_operatori(op)
        return op.to_dict()
    
    def update(self, operatori_id, data):
        """Update existing operator."""
        from my_project.domain import Operatori
        op = Operatori.from_dict(data)
        self.dao.update_operatori(operatori_id, op)
        return self.get_by_id(operatori_id)
    
    def delete(self, operatori_id):
        """Delete operator."""
        return self.dao.delete_operatori(operatori_id)
    
    def get_by_viddilennia(self, viddilennia_id):
        """Get all operators for a specific office."""
        operators = self.dao.get_by_viddilennia(viddilennia_id)
        return [op.to_dict() for op in operators if op]
