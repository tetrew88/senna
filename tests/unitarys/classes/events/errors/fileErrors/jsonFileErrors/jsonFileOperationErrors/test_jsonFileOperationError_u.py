"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileOperationError
    target = JsonFileTarget()
    mothers = (FileOperationError, JsonFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonFileOperationError",
        "event": "json file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file operation error",
        "classDescription": "class contained all basic information/functinality of all json file operation error of the core"
    }
