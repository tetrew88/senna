"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedInitializeJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeJsonFile
    target = JsonFileTarget()
    mothers = (FailedInitializeFile, JsonFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonFileLifeCycleError",
        "event": "failed initialize json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize json file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize json file error"
    }
