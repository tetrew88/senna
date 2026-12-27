"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileValidityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileValidityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileValidityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileValidityChecked
    target = ConfigFileTarget()
    mothers = (ConfigFileAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileAccessEvent",
        "event": "config file validity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file validity checked event",
        "classDescription": "class contained all basic information/functinality of a config file validity checked event"
    }
