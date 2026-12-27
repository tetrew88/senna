"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.invalidBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (InvalidConfigFile, BytesConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileAccessError",
        "event": "invalid bytes config file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid bytes config file error",
        "classDescription": "class contained all basic information/functinality of a invalid bytes config file error"
    }
