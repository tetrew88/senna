"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.jsonFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileWriteError
    target = JsonFileTarget()
    mothers = (FileWriteError, JsonFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonFileWriteError",
        "event": "json file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json file write error",
        "classDescription": "class contained all basic information/functinality of all json file write error of the core"
    }
