class CommonSystemToolTests_s:
    """
        security tests shared by the tools which read the informations of the system

            each test class inherit of this class and give:
                coreClass: class to test

            a test class can write again a test: its own version is then used

            test list:
                locked_tool_can_not_be_changed
                corrupted_payloads
    """

    coreClass = None

    def test_security_locked_tool_can_not_be_changed(self):
        lockedTool = self.coreClass(id=1, toolName="locked tool", readOnly=True)
        checksum = lockedTool.checksum

        for attributeName, forgedValue in [("toolName", "forged"), ("toolConfig", {"forged": True}), ("description", "forged"), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(lockedTool, attributeName, forgedValue)

        assert lockedTool.update({"toolName": "forged"}) == False
        assert lockedTool.from_dict(self.coreClass(id=2, readOnly=False).to_dict()) == False
        assert lockedTool.checksum == checksum

    def test_security_corrupted_payloads(self):
        tool = self.coreClass(id=1, readOnly=False)
        checksum = tool.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert tool.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert tool.from_bytes(payload) == False

        assert tool.checksum == checksum
