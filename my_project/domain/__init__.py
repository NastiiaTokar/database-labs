from dataclasses import dataclass
from typing import Optional
from datetime import date
from decimal import Decimal


@dataclass
class Cities:
    id_city: int
    city_name: str
    region: str
    
    @classmethod
    def from_row(cls, row):
        """Create Cities object from database row."""
        if row is None:
            return None
        return cls(
            id_city=row[0],
            city_name=row[1],
            region=row[2]
        )
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            'id_city': self.id_city,
            'city_name': self.city_name,
            'region': self.region
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create Cities object from dictionary."""
        return cls(
            id_city=data.get('id_city'),
            city_name=data.get('city_name'),
            region=data.get('region')
        )


@dataclass
class Viddilennia:
    id_viddilennia: int
    city: str
    adress: str
    phone: str
    id_city: int
    
    @classmethod
    def from_row(cls, row):
        """Create Viddilennia object from database row."""
        if row is None:
            return None
        return cls(
            id_viddilennia=row[0],
            city=row[1],
            adress=row[2],
            phone=row[3],
            id_city=row[4]
        )
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            'id_viddilennia': self.id_viddilennia,
            'city': self.city,
            'adress': self.adress,
            'phone': self.phone,
            'id_city': self.id_city
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create Viddilennia object from dictionary."""
        return cls(
            id_viddilennia=data.get('id_viddilennia'),
            city=data.get('city'),
            adress=data.get('adress'),
            phone=data.get('phone'),
            id_city=data.get('id_city')
        )


@dataclass
class Korystuvachi:
    id_korystuvachi: int
    name: str
    surname: str
    phone: str
    email: str
    
    @classmethod
    def from_row(cls, row):
        """Create Korystuvachi object from database row."""
        if row is None:
            return None
        return cls(
            id_korystuvachi=row[0],
            name=row[1],
            surname=row[2],
            phone=row[3],
            email=row[4]
        )
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            'id_korystuvachi': self.id_korystuvachi,
            'name': self.name,
            'surname': self.surname,
            'phone': self.phone,
            'email': self.email
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create Korystuvachi object from dictionary."""
        return cls(
            id_korystuvachi=data.get('id_korystuvachi'),
            name=data.get('name'),
            surname=data.get('surname'),
            phone=data.get('phone'),
            email=data.get('email')
        )


@dataclass
class PosylkyTypes:
    id_type: int
    type_name: str
    
    @classmethod
    def from_row(cls, row):
        """Create PosylkyTypes object from database row."""
        if row is None:
            return None
        return cls(
            id_type=row[0],
            type_name=row[1]
        )
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            'id_type': self.id_type,
            'type_name': self.type_name
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create PosylkyTypes object from dictionary."""
        return cls(
            id_type=data.get('id_type'),
            type_name=data.get('type_name')
        )


@dataclass
class Posylky:
    id_posylky: int
    description: str
    weight: Decimal
    status: str
    id_vidpravnyka: int
    id_otrymuvacha: int
    id_type: int
    
    @classmethod
    def from_row(cls, row):
        """Create Posylky object from database row."""
        if row is None:
            return None
        return cls(
            id_posylky=row[0],
            description=row[1],
            weight=row[2],
            status=row[3],
            id_vidpravnyka=row[4],
            id_otrymuvacha=row[5],
            id_type=row[6]
        )
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            'id_posylky': self.id_posylky,
            'description': self.description,
            'weight': float(self.weight) if self.weight else None,
            'status': self.status,
            'id_vidpravnyka': self.id_vidpravnyka,
            'id_otrymuvacha': self.id_otrymuvacha,
            'id_type': self.id_type
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create Posylky object from dictionary."""
        return cls(
            id_posylky=data.get('id_posylky'),
            description=data.get('description'),
            weight=Decimal(str(data.get('weight'))) if data.get('weight') else None,
            status=data.get('status'),
            id_vidpravnyka=data.get('id_vidpravnyka'),
            id_otrymuvacha=data.get('id_otrymuvacha'),
            id_type=data.get('id_type')
        )


@dataclass
class Kureri:
    id_kureri: int
    name: str
    surname: str
    phone: str
    
    @classmethod
    def from_row(cls, row):
        """Create Kureri object from database row."""
        if row is None:
            return None
        return cls(
            id_kureri=row[0],
            name=row[1],
            surname=row[2],
            phone=row[3]
        )
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            'id_kureri': self.id_kureri,
            'name': self.name,
            'surname': self.surname,
            'phone': self.phone
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create Kureri object from dictionary."""
        return cls(
            id_kureri=data.get('id_kureri'),
            name=data.get('name'),
            surname=data.get('surname'),
            phone=data.get('phone')
        )


@dataclass
class Operatori:
    id_operatori: int
    name: str
    surname: str
    id_viddilennia: int
    
    @classmethod
    def from_row(cls, row):
        """Create Operatori object from database row."""
        if row is None:
            return None
        return cls(
            id_operatori=row[0],
            name=row[1],
            surname=row[2],
            id_viddilennia=row[3]
        )
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            'id_operatori': self.id_operatori,
            'name': self.name,
            'surname': self.surname,
            'id_viddilennia': self.id_viddilennia
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create Operatori object from dictionary."""
        return cls(
            id_operatori=data.get('id_operatori'),
            name=data.get('name'),
            surname=data.get('surname'),
            id_viddilennia=data.get('id_viddilennia')
        )


@dataclass
class Dostavky:
    id_dostavky: int
    id_posylky: int
    id_vidprav_viddil: int
    id_otrym_viddil: int
    id_kurera: int
    data_vidpravlennia: date
    data_dostavky: date
    
    @classmethod
    def from_row(cls, row):
        """Create Dostavky object from database row."""
        if row is None:
            return None
        return cls(
            id_dostavky=row[0],
            id_posylky=row[1],
            id_vidprav_viddil=row[2],
            id_otrym_viddil=row[3],
            id_kurera=row[4],
            data_vidpravlennia=row[5],
            data_dostavky=row[6]
        )
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            'id_dostavky': self.id_dostavky,
            'id_posylky': self.id_posylky,
            'id_vidprav_viddil': self.id_vidprav_viddil,
            'id_otrym_viddil': self.id_otrym_viddil,
            'id_kurera': self.id_kurera,
            'data_vidpravlennia': self.data_vidpravlennia.isoformat() if self.data_vidpravlennia else None,
            'data_dostavky': self.data_dostavky.isoformat() if self.data_dostavky else None
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create Dostavky object from dictionary."""
        return cls(
            id_dostavky=data.get('id_dostavky'),
            id_posylky=data.get('id_posylky'),
            id_vidprav_viddil=data.get('id_vidprav_viddil'),
            id_otrym_viddil=data.get('id_otrym_viddil'),
            id_kurera=data.get('id_kurera'),
            data_vidpravlennia=data.get('data_vidpravlennia'),
            data_dostavky=data.get('data_dostavky')
        )


@dataclass
class HistoryPosylok:
    id_history: int
    id_posylky: int
    id_viddilennia: int
    status: str
    
    @classmethod
    def from_row(cls, row):
        """Create HistoryPosylok object from database row."""
        if row is None:
            return None
        return cls(
            id_history=row[0],
            id_posylky=row[1],
            id_viddilennia=row[2],
            status=row[3]
        )
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            'id_history': self.id_history,
            'id_posylky': self.id_posylky,
            'id_viddilennia': self.id_viddilennia,
            'status': self.status
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create HistoryPosylok object from dictionary."""
        return cls(
            id_history=data.get('id_history'),
            id_posylky=data.get('id_posylky'),
            id_viddilennia=data.get('id_viddilennia'),
            status=data.get('status')
        )


@dataclass
class Platezhi:
    id_oplata: int
    id_posylky: int
    suma: Decimal
    data_platizhu: date
    sposib_oplaty: str
    
    @classmethod
    def from_row(cls, row):
        """Create Platezhi object from database row."""
        if row is None:
            return None
        return cls(
            id_oplata=row[0],
            id_posylky=row[1],
            suma=row[2],
            data_platizhu=row[3],
            sposib_oplaty=row[4]
        )
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            'id_oplata': self.id_oplata,
            'id_posylky': self.id_posylky,
            'suma': float(self.suma) if self.suma else None,
            'data_platizhu': self.data_platizhu.isoformat() if self.data_platizhu else None,
            'sposib_oplaty': self.sposib_oplaty
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create Platezhi object from dictionary."""
        return cls(
            id_oplata=data.get('id_oplata'),
            id_posylky=data.get('id_posylky'),
            suma=Decimal(str(data.get('suma'))) if data.get('suma') else None,
            data_platizhu=data.get('data_platizhu'),
            sposib_oplaty=data.get('sposib_oplaty')
        )
