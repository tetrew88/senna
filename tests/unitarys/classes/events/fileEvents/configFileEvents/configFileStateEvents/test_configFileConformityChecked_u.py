"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileConformityChecked
    target = ConfigFileTarget()
    mothers = (FileConformityChecked, ConfigFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "configFileStateEvent",
        "event": "config file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file conformity checked event",
        "classDescription": "class contained all basic information/functinality of a config file conformity checked event"
    }
