"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.invalidBytesConfigFileData import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidBytesConfigFileData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidBytesConfigFileData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidBytesConfigFileData
    target = BytesConfigFileTarget()
    mothers = (InvalidBytesFileData, InvalidConfigFileData, BytesConfigFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "bytesConfigFileWriteError",
        "event": "invalid bytes config file data",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid bytes config file data error",
        "classDescription": "class contained all basic information/functinality of a invalid bytes config file data error"
    }
