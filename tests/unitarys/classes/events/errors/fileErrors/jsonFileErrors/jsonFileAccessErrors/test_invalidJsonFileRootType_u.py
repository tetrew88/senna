"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.invalidJsonFileRootType import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidJsonFileRootType_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidJsonFileRootType

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidJsonFileRootType
    target = JsonFileTarget()
    mothers = (JsonFileAccessError,)
    defaultValues = {
        "expectedRootType": "object",
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonFileAccessError",
        "event": "invalid json file root type",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid json file root type error",
        "classDescription": "class contained all basic information/functinality of a invalid json file root type error"
    }
