from my_project.dao.general_dao import GeneralDAO
from my_project.domain import Kureri


class KureriDAO(GeneralDAO):
    """DAO for Kureri table."""
    
    def __init__(self):
        super().__init__('kureri', 'id_kureri')
    
    def get_all_kureri(self):
        """Get all couriers as domain objects."""
        rows = self.find_all()
        return [Kureri.from_row(row) for row in rows]
    
    def get_kureri_by_id(self, kureri_id):
        """Get courier by ID as domain object."""
        row = self.find_by_id(kureri_id)
        return Kureri.from_row(row)
    
    def create_kureri(self, kureri):
        """Create new courier."""
        values = (kureri.id_kureri, kureri.name, kureri.surname, kureri.phone)
        return self.insert(values)
    
    def update_kureri(self, kureri_id, kureri):
        """Update existing courier."""
        columns = ['name', 'surname', 'phone']
        values = (kureri.name, kureri.surname, kureri.phone)
        return self.update(kureri_id, columns, values)
    
    def delete_kureri(self, kureri_id):
        """Delete courier by ID."""
        return self.delete(kureri_id)
