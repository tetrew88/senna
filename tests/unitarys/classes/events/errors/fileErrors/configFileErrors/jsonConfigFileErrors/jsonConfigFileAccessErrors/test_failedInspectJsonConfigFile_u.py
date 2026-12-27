"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedInspectJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedInspectJsonFile, FailedInspectConfigFile, JsonConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "jsonConfigFileAccessError",
        "event": "failed inspect json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect json config file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect json config file error"
    }
