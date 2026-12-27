"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.failedUpdateJsonFileContent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonFileContent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFileContent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonFileContent
    target = JsonFileTarget()
    mothers = (JsonFileWriteError,)
    defaultValues = {
        "modifiedKeys": [],
        "fileAction": "update",
        "eventType": "jsonFileWriteError",
        "event": "failed update json file content",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json file content error",
        "classDescription": "class contained all basic information/functinality of a failed update json file content error"
    }
