from my_project.dao.general_dao import GeneralDAO
from my_project.domain import Dostavky, Posylky


class DostavkyDAO(GeneralDAO):
    """DAO for Dostavky table."""
    
    def __init__(self):
        super().__init__('dostavky', 'id_dostavky')
    
    def get_all_dostavky(self):
        """Get all deliveries as domain objects."""
        rows = self.find_all()
        return [Dostavky.from_row(row) for row in rows]
    
    def get_dostavky_by_id(self, dostavky_id):
        """Get delivery by ID as domain object."""
        row = self.find_by_id(dostavky_id)
        return Dostavky.from_row(row)
    
    def create_dostavky(self, dostavky):
        """Create new delivery."""
        values = (dostavky.id_dostavky, dostavky.id_posylky,
                 dostavky.id_vidprav_viddil, dostavky.id_otrym_viddil,
                 dostavky.id_kurera, dostavky.data_vidpravlennia,
                 dostavky.data_dostavky)
        return self.insert(values)
    
    def update_dostavky(self, dostavky_id, dostavky):
        """Update existing delivery."""
        columns = ['id_posylky', 'id_vidprav_viddil', 'id_otrym_viddil',
                  'id_kurera', 'data_vidpravlennia', 'data_dostavky']
        values = (dostavky.id_posylky, dostavky.id_vidprav_viddil,
                 dostavky.id_otrym_viddil, dostavky.id_kurera,
                 dostavky.data_vidpravlennia, dostavky.data_dostavky)
        return self.update(dostavky_id, columns, values)
    
    def delete_dostavky(self, dostavky_id):
        """Delete delivery by ID."""
        return self.delete(dostavky_id)
    
    def get_packages_by_courier(self, courier_id):
        """Get all packages delivered by a specific courier (M:M relationship)."""
        query = """
            SELECT p.* FROM posylky p
            INNER JOIN dostavky d ON p.id_posylky = d.id_posylky
            WHERE d.id_kurera = %s
        """
        rows = self.execute_query(query, (courier_id,))
        return [Posylky.from_row(row) for row in rows]
