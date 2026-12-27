class CommonSystemComponentTests_f:
    """
        functional tests shared by the components of a system

            each test class inherit of this class and give:
                coreClass: class to test
                instance: instance of the class to test, created by the setUp

            a test class can write again a test: its own version is then used

            test list:
                transmission_then_clone
                modification_is_found_by_diff
    """

    coreClass = None

    def test_scenario_transmission_then_clone(self):
        received = self.instance

        for number in range(3):
            received = self.coreClass.__init_from_bytes__(received.to_bytes())

        assert received == self.instance
        assert received.checksum == self.instance.checksum

        clone = received.clone(readOnly=False)
        assert isinstance(clone, self.coreClass)
        assert clone.uuid != received.uuid
        assert clone.isConform == True

    def test_scenario_modification_is_found_by_diff(self):
        other = self.coreClass.__init_from_dict__(self.instance.to_dict())
        assert self.instance.diff(other) == {}

        other.systemId = 99
        assert other != self.instance
        assert self.instance.diff(other)["systemId"] == {"old": 7, "new": 99}
