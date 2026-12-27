"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedCreateJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateJsonFile
    target = JsonFileTarget()
    mothers = (FailedCreateFile, JsonFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonFileLifeCycleError",
        "event": "failed create json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create json file error",
        "classDescription": "class contained all basic information/functinality of a failed create json file error"
    }
