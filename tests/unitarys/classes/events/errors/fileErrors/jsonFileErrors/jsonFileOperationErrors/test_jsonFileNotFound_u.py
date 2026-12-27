"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileNotFound
    target = JsonFileTarget()
    mothers = (FileNotFound, JsonFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonFileOperationError",
        "event": "json file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of json file not found error",
        "classDescription": "class contained all basic information/functinality of a json file not found error"
    }
