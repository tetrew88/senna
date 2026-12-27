"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.configFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileLifeCycleError
    target = ConfigFileTarget()
    mothers = (FileLifeCycleError, ConfigFileError)
    defaultValues = {
        "eventType": "configFileLifeCycleError",
        "event": "config file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of config file life cycle error",
        "classDescription": "class contained all basic information/functinality of all config file life cycle error of the core"
    }
