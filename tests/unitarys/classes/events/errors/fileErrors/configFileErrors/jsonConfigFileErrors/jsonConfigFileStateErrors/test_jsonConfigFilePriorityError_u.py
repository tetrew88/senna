"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFilePriorityError
    target = JsonConfigFileTarget()
    mothers = (JsonFilePriorityError, ConfigFilePriorityError, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "jsonConfigFileStateError",
        "event": "json config file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of json config file priority error",
        "classDescription": "class contained all basic information/functinality of a json config file priority error"
    }
