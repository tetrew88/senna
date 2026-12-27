"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileAccessError
    target = JsonFileTarget()
    mothers = (FileAccessError, JsonFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonFileAccessError",
        "event": "json file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of json file access error",
        "classDescription": "class contained all basic information/functinality of all json file access error of the core"
    }
