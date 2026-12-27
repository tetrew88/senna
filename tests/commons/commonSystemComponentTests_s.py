class CommonSystemComponentTests_s:
    """
        security tests shared by the components of a system

            each test class inherit of this class and give:
                coreClass: class to test
                instance: instance of the class to test, created by the setUp

            a test class can write again a test: its own version is then used

            test list:
                corrupted_payloads
    """

    coreClass = None

    def test_security_corrupted_payloads(self):
        checksum = self.instance.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.instance.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.instance.from_bytes(payload) == False

        assert self.instance.checksum == checksum
