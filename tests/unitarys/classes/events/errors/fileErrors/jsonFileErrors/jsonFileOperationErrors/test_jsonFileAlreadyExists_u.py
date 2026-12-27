"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileAlreadyExists
    target = JsonFileTarget()
    mothers = (FileAlreadyExists, JsonFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonFileOperationError",
        "event": "json file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json file already exists error",
        "classDescription": "class contained all basic information/functinality of a json file already exists error"
    }
