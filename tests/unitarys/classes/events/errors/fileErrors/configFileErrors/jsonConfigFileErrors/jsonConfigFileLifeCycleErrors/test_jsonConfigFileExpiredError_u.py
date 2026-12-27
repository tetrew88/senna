"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.jsonConfigFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileExpiredError
    target = JsonConfigFileTarget()
    mothers = (JsonFileExpiredError, ConfigFileExpiredError, JsonConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleError",
        "event": "json config file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of json config file expired error",
        "classDescription": "class contained all basic information/functinality of a json config file expired error"
    }
