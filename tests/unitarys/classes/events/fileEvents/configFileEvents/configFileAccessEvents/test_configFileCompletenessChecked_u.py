"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileCompletenessChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileCompletenessChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileCompletenessChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileCompletenessChecked
    target = ConfigFileTarget()
    mothers = (ConfigFileAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileAccessEvent",
        "event": "config file completeness checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file completeness checked event",
        "classDescription": "class contained all basic information/functinality of a config file completeness checked event"
    }
