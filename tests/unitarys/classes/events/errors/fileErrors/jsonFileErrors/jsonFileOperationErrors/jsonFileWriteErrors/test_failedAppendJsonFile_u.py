"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.failedAppendJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendJsonFile
    target = JsonFileTarget()
    mothers = (FailedAppendFile, JsonFileWriteError)
    defaultValues = {
        "fileAction": "append",
        "eventType": "jsonFileWriteError",
        "event": "failed append json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append json file error",
        "classDescription": "class contained all basic information/functinality of a failed append json file error"
    }
