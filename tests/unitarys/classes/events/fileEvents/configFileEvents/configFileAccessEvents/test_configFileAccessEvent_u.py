"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileAccessEvent
    target = ConfigFileTarget()
    mothers = (FileAccessEvent, ConfigFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "configFileAccessEvent",
        "event": "config file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file access event",
        "classDescription": "class contained all basic information/functinality of a config file access event"
    }
