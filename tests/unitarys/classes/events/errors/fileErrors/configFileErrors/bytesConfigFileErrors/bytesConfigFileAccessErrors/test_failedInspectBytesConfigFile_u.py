"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.failedInspectBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedInspectBytesFile, FailedInspectConfigFile, BytesConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "bytesConfigFileAccessError",
        "event": "failed inspect bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect bytes config file error"
    }
