from my_project.dao.platezhi_dao import PlatezhiDAO


class PlatezhiService:
    """Service layer for Platezhi."""
    
    def __init__(self):
        self.dao = PlatezhiDAO()
    
    def get_all(self):
        """Get all payments."""
        payments = self.dao.get_all_platezhi()
        return [payment.to_dict() for payment in payments if payment]
    
    def get_by_id(self, platezhi_id):
        """Get payment by ID."""
        payment = self.dao.get_platezhi_by_id(platezhi_id)
        return payment.to_dict() if payment else None
    
    def create(self, data):
        """Create new payment."""
        from my_project.domain import Platezhi
        payment = Platezhi.from_dict(data)
        self.dao.create_platezhi(payment)
        return payment.to_dict()
    
    def update(self, platezhi_id, data):
        """Update existing payment."""
        from my_project.domain import Platezhi
        payment = Platezhi.from_dict(data)
        self.dao.update_platezhi(platezhi_id, payment)
        return self.get_by_id(platezhi_id)
    
    def delete(self, platezhi_id):
        """Delete payment."""
        return self.dao.delete_platezhi(platezhi_id)
