"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.invalidJsonConfigFileData import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidJsonConfigFileData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidJsonConfigFileData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidJsonConfigFileData
    target = JsonConfigFileTarget()
    mothers = (InvalidJsonFileData, InvalidConfigFileData, JsonConfigFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "jsonConfigFileWriteError",
        "event": "invalid json config file data",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid json config file data error",
        "classDescription": "class contained all basic information/functinality of a invalid json config file data error"
    }
