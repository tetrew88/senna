"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedReadJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadJsonFile
    target = JsonFileTarget()
    mothers = (FailedReadFile, JsonFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonFileAccessError",
        "event": "failed read json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read json file error",
        "classDescription": "class contained all basic information/functinality of a failed read json file error"
    }
