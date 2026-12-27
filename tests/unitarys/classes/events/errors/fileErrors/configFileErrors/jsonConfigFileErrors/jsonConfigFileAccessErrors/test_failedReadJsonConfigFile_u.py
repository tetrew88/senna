"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedReadJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedReadJsonFile, FailedReadConfigFile, JsonConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonConfigFileAccessError",
        "event": "failed read json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read json config file error",
        "classDescription": "class contained all basic information/functinality of a failed read json config file error"
    }
