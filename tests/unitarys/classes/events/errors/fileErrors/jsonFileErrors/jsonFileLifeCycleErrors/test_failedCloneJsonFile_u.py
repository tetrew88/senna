"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedCloneJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneJsonFile
    target = JsonFileTarget()
    mothers = (FailedCloneFile, JsonFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonFileLifeCycleError",
        "event": "failed clone json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone json file error",
        "classDescription": "class contained all basic information/functinality of a failed clone json file error"
    }
