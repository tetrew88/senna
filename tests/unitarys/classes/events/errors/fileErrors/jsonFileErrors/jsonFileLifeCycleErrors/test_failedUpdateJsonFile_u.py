"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedUpdateJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonFile
    target = JsonFileTarget()
    mothers = (FailedUpdateFile, JsonFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonFileLifeCycleError",
        "event": "failed update json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json file error",
        "classDescription": "class contained all basic information/functinality of a failed update json file error"
    }
