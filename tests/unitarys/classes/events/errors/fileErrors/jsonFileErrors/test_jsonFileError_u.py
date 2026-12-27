"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileError
    target = JsonFileTarget()
    mothers = (JsonFileEvent, FileError)
    defaultValues = {
        "eventType": "jsonFileError",
        "event": "json file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file error",
        "classDescription": "class contained all basic information/functinality of all json file error of the core"
    }
