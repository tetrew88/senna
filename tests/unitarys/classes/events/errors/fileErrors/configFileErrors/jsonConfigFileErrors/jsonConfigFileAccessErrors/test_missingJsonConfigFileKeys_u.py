"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.missingJsonConfigFileKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_missingJsonConfigFileKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MissingJsonConfigFileKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MissingJsonConfigFileKeys
    target = JsonConfigFileTarget()
    mothers = (MissingConfigFileKeys, JsonConfigFileAccessError)
    defaultValues = {
        "missingKeys": [],
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileAccessError",
        "event": "missing json config file keys",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of missing json config file keys error",
        "classDescription": "class contained all basic information/functinality of a missing json config file keys error"
    }
