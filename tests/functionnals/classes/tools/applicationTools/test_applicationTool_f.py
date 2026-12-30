"""extra import"""
import os
import unittest

"""core imports"""
from classes.tools.applicationTools.applicationTool import *
from tests.commons.testHelpers.testApplications import *

class Test_applicationTool_f(ApplicationTests, unittest.TestCase):
    """
        functional testing class of the ApplicationTool

            heritage:
                ApplicationTests

            test scenarios:
                1. The tool is saved, transmitted and built again
                2. An author corrects its application with the help of the errors, then the user authorizes it
                3. A new version of an application must be authorized again
    """

    def test_scenario_serialization_pipeline(self):
        source = ApplicationTool(id=5, toolName="exported tool", toolConfig={"option": 1}, readOnly=False)
        received = ApplicationTool.__init_from_bytes__(source.to_bytes())
        assert received == source
        assert received.checksum == source.checksum
        assert "toolName: exported tool" in str(received)

    def test_scenario_correction_of_an_application(self):
        path = self.create_folder("clock", startFile="clock.py", version="")
        assert ApplicationTool.find_applications(self.applicationsDirectory) == []
        assert ApplicationTool.find_refused_applications(self.applicationsDirectory) == [path]
        assert len(ApplicationTool.get_application_errors(path)) == 1

        assert ApplicationTool.write_application_sheet(path, {"name": "clock", "version": "1.0.0", "startFile": "clock.py"}) == True
        assert ApplicationTool.get_application_errors(path) == ["startFile is not found"]

        self.write_file(os.path.join(path, "clock.py"), WAITING_CODE)
        assert ApplicationTool.find_applications(self.applicationsDirectory) == [path]
        assert ApplicationTool.authorize_application(path, ApplicationTool.get_application_checksum(path)) == True
        assert ApplicationTool.is_application_authorized(path) == True

    def test_scenario_new_version(self):
        path = self.create_folder()
        firstChecksum = ApplicationTool.get_application_checksum(path)
        assert ApplicationTool.authorize_application(path, firstChecksum) == True

        self.write_file(os.path.join(path, "main.py"), WAITING_CODE + "\n# new version\n")
        assert ApplicationTool.is_application_authorized(path) == False

        # the content shown to the user is not the current one
        assert ApplicationTool.authorize_application(path, firstChecksum) == False
        assert ApplicationTool.authorize_application(path, ApplicationTool.get_application_checksum(path)) == True
        assert ApplicationTool.is_application_authorized(path) == True
