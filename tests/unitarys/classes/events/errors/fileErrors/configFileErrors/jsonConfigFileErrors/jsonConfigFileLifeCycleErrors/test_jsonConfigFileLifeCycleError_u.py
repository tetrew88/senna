"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.jsonConfigFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileLifeCycleError
    target = JsonConfigFileTarget()
    mothers = (JsonFileLifeCycleError, ConfigFileLifeCycleError, JsonConfigFileError)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleError",
        "event": "json config file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json config file life cycle error",
        "classDescription": "class contained all basic information/functinality of all json config file life cycle error of the core"
    }
