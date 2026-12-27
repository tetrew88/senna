class CommonSystemComponentTests_u:
    """
        unitary tests shared by the components of a system

            each test class inherit of this class and give:
                coreClass: class to test
                instance: instance of the class to test, created by the setUp

            a test class can write again a test: its own version is then used

            test list:
                systemId
                update
                from_dict
    """

    coreClass = None

    def test_systemId(self):
        self.instance.systemId = 8
        assert self.instance.systemId == 8

        with self.assertRaises(TypeError):
            self.instance.systemId = "bad"
        assert self.instance.systemId == 8

        self.instance.lock()
        with self.assertRaises(PermissionError):
            self.instance.systemId = 8

    def test_update(self):
        assert self.instance.update({
            "systemId": 8,
            "description": "updated"
        }) == True
        assert self.instance.systemId == 8
        assert self.instance.description == "updated"

        assert self.instance.update({"unknownKey": 1}) == False
        assert self.instance.update("not_a_dict") == False
        assert self.instance.update({"readOnly": True}) == True
        assert self.instance.update({"systemId": 99}) == False

    def test_from_dict(self):
        target = self.coreClass(readOnly=False)
        assert target.from_dict(self.instance.to_dict()) == True
        assert target == self.instance

        checksum = target.checksum
        corrupted = self.instance.to_dict() | {"systemId": "bad"}
        assert target.from_dict(corrupted) == False
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.instance.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.instance.to_dict()) == False
