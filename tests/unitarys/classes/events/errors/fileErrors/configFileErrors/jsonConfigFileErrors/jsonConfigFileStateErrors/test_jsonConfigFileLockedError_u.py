"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileLockedError
    target = JsonConfigFileTarget()
    mothers = (JsonFileLockedError, ConfigFileLockedError, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonConfigFileStateError",
        "event": "json config file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of json config file locked error",
        "classDescription": "class contained all basic information/functinality of a json config file locked error"
    }
