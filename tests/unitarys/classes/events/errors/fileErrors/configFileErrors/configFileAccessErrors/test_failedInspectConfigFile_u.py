"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedInspectConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectConfigFile
    target = ConfigFileTarget()
    mothers = (FailedInspectFile, ConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "configFileAccessError",
        "event": "failed inspect config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect config file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect config file error"
    }
