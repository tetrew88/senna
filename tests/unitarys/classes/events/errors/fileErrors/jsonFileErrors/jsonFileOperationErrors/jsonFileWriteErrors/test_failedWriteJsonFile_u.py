"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.failedWriteJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteJsonFile
    target = JsonFileTarget()
    mothers = (FailedWriteFile, JsonFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "jsonFileWriteError",
        "event": "failed write json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write json file error",
        "classDescription": "class contained all basic information/functinality of a failed write json file error"
    }
