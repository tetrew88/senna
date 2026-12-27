"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileAccessDenied
    target = JsonFileTarget()
    mothers = (FileAccessDenied, JsonFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonFileAccessError",
        "event": "json file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of json file access denied error",
        "classDescription": "class contained all basic information/functinality of a json file access denied error"
    }
