class CommonSystemToolTests_f:
    """
        functional tests shared by the tools which read the informations of the system

            each test class inherit of this class and give:
                coreClass: class to test

            a test class can write again a test: its own version is then used

            test list:
                serialization_pipeline
    """

    coreClass = None

    def test_scenario_serialization_pipeline(self):
        source = self.coreClass(id=5, toolName="exported tool", toolConfig={"option": 1}, readOnly=False)
        received = self.coreClass.__init_from_bytes__(source.to_bytes())
        assert received == source
        assert received.checksum == source.checksum

        target = self.coreClass(readOnly=False)
        assert target.from_json(source.to_json()) == True
        assert target == source

        clone = source.clone(readOnly=False)
        assert clone.uuid != source.uuid
        assert clone.toolConfig == source.toolConfig
        assert "toolName: exported tool" in str(clone)
