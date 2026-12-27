"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileReadOnlyError
    target = JsonConfigFileTarget()
    mothers = (JsonFileReadOnlyError, ConfigFileReadOnlyError, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonConfigFileStateError",
        "event": "json config file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of json config file read only error",
        "classDescription": "class contained all basic information/functinality of a json config file read only error"
    }
