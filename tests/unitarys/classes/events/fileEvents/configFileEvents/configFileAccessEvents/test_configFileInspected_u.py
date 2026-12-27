"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileInspected
    target = ConfigFileTarget()
    mothers = (FileInspected, ConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "configFileAccessEvent",
        "event": "config file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file inspected event",
        "classDescription": "class contained all basic information/functinality of a config file inspected event"
    }
