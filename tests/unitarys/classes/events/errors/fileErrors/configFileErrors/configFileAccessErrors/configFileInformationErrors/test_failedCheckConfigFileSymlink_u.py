"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckConfigFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckConfigFileSymlink
    target = ConfigFileTarget()
    mothers = (FailedCheckFileSymlink, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileInformationError",
        "event": "failed check config file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check config file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check config file symlink error"
    }
