"""extra import"""
import json

class CommonClassTests_u:
    """
        unitary tests shared by all the classes of the core, except the events and errors

            each test class inherit of this class and give:
                coreClass: class to test
                instance: instance of the class to test, created by the setUp

            a test class can write again a test: its own version is then used

            test list:
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                class built again by a mod
    """

    coreClass = None

    def check_rebuilt_instance(self, rebuilt):
        """
            method used for check that the instance built again is the same as the instance saved
        """
        assert isinstance(rebuilt, self.coreClass)
        assert rebuilt == self.instance
        assert rebuilt.uuid == self.instance.uuid
        assert rebuilt.checksum == self.instance.checksum
        assert rebuilt.isConform == True

    def test__init_from_dict__(self):
        self.check_rebuilt_instance(self.coreClass.__init_from_dict__(self.instance.to_dict()))

        with self.assertRaises(TypeError):
            self.coreClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            self.coreClass.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        self.check_rebuilt_instance(self.coreClass.__init_from_json__(self.instance.to_json()))

        with self.assertRaises(TypeError):
            self.coreClass.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            self.coreClass.__init_from_json__("{invalid_json")
        with self.assertRaises(KeyError):
            self.coreClass.__init_from_json__('{"id": 1}')

    def test__init_from_bytes__(self):
        self.check_rebuilt_instance(self.coreClass.__init_from_bytes__(self.instance.to_bytes()))

        with self.assertRaises(TypeError):
            self.coreClass.__init_from_bytes__(False)
        with self.assertRaises(TypeError):
            self.coreClass.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            self.coreClass.__init_from_bytes__(b"\xff\xfe")
        with self.assertRaises(KeyError):
            self.coreClass.__init_from_bytes__(b'{"id": 1}')

    def test_mod_keeps_its_own_class(self):
        # a mod inherits of a class of the core without writing the __init_from_ methods again
        class ModClass(self.coreClass):
            pass

        for rebuilt in (ModClass.__init_from_dict__(self.instance.to_dict()), ModClass.__init_from_json__(self.instance.to_json()), ModClass.__init_from_bytes__(self.instance.to_bytes())):
            assert type(rebuilt) is ModClass
            assert rebuilt.to_dict() == self.instance.to_dict()
            assert type(rebuilt.clone()) is ModClass
