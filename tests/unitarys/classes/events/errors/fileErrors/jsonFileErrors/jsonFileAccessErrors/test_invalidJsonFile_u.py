"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.invalidJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidJsonFile
    target = JsonFileTarget()
    mothers = (JsonFileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonFileAccessError",
        "event": "invalid json file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid json file error",
        "classDescription": "class contained all basic information/functinality of a invalid json file error"
    }
