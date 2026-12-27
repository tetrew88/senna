"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonConfigFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonConfigFileSymlink
    target = JsonConfigFileTarget()
    mothers = (FailedCheckJsonFileSymlink, FailedCheckConfigFileSymlink, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed check json config file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json config file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check json config file symlink error"
    }
