"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.invalidJsonConfigFileRootType import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidJsonConfigFileRootType_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidJsonConfigFileRootType

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidJsonConfigFileRootType
    target = JsonConfigFileTarget()
    mothers = (InvalidJsonFileRootType, JsonConfigFileAccessError)
    defaultValues = {
        "expectedRootType": "object",
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileAccessError",
        "event": "invalid json config file root type",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid json config file root type error",
        "classDescription": "class contained all basic information/functinality of a invalid json config file root type error"
    }
