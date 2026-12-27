"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.invalidJsonFileData import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidJsonFileData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidJsonFileData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidJsonFileData
    target = JsonFileTarget()
    mothers = (JsonFileWriteError,)
    defaultValues = {
        "fileAction": "write",
        "eventType": "jsonFileWriteError",
        "event": "invalid json file data",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid json file data error",
        "classDescription": "class contained all basic information/functinality of a invalid json file data error"
    }
