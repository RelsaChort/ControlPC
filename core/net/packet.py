import json
import copy
class PacketManager:
    """
    Класс для создания пакетов единой архитектуры
    """
    
    #const
    COMMANDS = frozenset([
        'start',
        'shutdown',
        'reboot',
        'screenshot',
        'minimize'
        ])
    PACK_SCHEMA = {
        "version": int,
        "tg_id": str,
        "command": str,
        "args": dict
    }   
    #----------- проверка пакета -----------
    @classmethod
    def _check_extra_keys(cls, pack: dict):
        cls._validate_packet_type(pack)
        for key in pack:
            if not key in cls.PACK_SCHEMA:
                raise TypeError(f'Ключ {key} лишний!')
            
    @classmethod
    def _check_pack_structure(cls, pack: dict):
        cls._validate_packet_type(pack)
        for key, expected_type in cls.PACK_SCHEMA.items():
            if key not in pack:
                raise TypeError(f'Неправильный формат пакета! Отсуствует ключ: {key}')
            elif not isinstance(pack[key], expected_type):
                raise TypeError(f'Ключ {key} имеет недопустимый тип {type(pack[key])}. Нужен {expected_type}')
            
    @classmethod
    def _check_pack_command(cls, command: str):
        if not isinstance(command, str):
            raise TypeError('command должен быть строкой!')
        if not command in cls.COMMANDS:
            raise KeyError(f'Команда {command} не найдена.')
        
    @staticmethod
    def _validate_packet_type(pack):
        if not (isinstance(pack, dict)):
            raise TypeError(f'pack должен быть словарём!')
        
    @classmethod
    def _validate_pack(cls, pack: dict):
        """
        Проверяет пакет на следующие пункты:
        1) Наличие всех ключей
        2) Совпадение типов содержимого по ключам
        3) Допустимость команд
        4) Наличие лишних ключей
        Args:
            pack (dict): Пакет на проверку
        """
        cls._validate_packet_type(pack)
        cls._check_pack_structure(pack)
        cls._check_extra_keys(pack)
        cls._check_pack_command(pack['command'])
    
    # удалил из-за перехода на gRPC, туда принимается словарь.
    #----------- перевод пакета в байты и обратно -----------
    # @classmethod
    # def _dict_to_bytes(cls, msg: dict) -> bytes:
    #     """
    #     Переводит словарь в байты для передачи между сокетами
        
    #     Args:
    #         msg (dict): пакет для передачи
        
    #     Returns:
    #         bytes: байты для передачи
    #     """
    #     cls._validate_pack(msg)
    #     return json.dumps(msg).encode('utf-8')
    
    # @staticmethod
    # def _bytes_to_dict(bytes_msg: bytes) -> dict:
    #     """
    #     Переводит пакет байтов в словарь
        
    #     Args:
    #         bytes_msg (bytes): полученные байты
            
    #     Returns:
    #         dict: полученный пакет в виде словаря
    #     """
    #     msg = bytes_msg.decode('utf-8')
    #     msg_json_dict = json.loads(msg)
    #     return msg_json_dict
    
    #----------- создание пакета -----------
    @staticmethod
    def _validate_arguments(version: int, tg_id: str, command: str, args: dict):
        """_summry_

        Args:
            version (int): версия программы
            tg_id (str): айди владельца устройства в тг
            command (str): команда
            args (dict): аргументы к команде

        Raises:
            TypeError: тип переменной не подошел
        """
        expected_types = {
            'version': (version, int),
            'tg_id': (tg_id, str),
            'command': (command, str),
            'args': (args, dict)
        }
        for name, (value, expected_type) in expected_types.items():
            if not isinstance(value, expected_type):
                raise TypeError(f'тип переменной {name} не подходит, нужно {expected_type.__name__}')
    
    @classmethod
    def _fill_packet(cls, version: int, tg_id: str, command: str, args: dict) -> dict:
        cls._validate_arguments(version, tg_id, command, args)
        pack = {}
        pack["version"] = version
        pack["tg_id"] = tg_id
        pack["command"] = command
        pack["args"] = args

        return pack
        
    @classmethod
    def build_packet(cls, tg_id: str, command: str, args: dict, version: int = 1):
        return cls._fill_packet(version, tg_id, command, args)