"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.configFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileExpiredError
    target = ConfigFileTarget()
    mothers = (FileExpiredError, ConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "configFileLifeCycleError",
        "event": "config file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of config file expired error",
        "classDescription": "class contained all basic information/functinality of a config file expired error"
    }
