"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileWriteEvents.configFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileWriteEvent
    target = ConfigFileTarget()
    mothers = (FileWriteEvent, ConfigFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "configFileWriteEvent",
        "event": "config file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file write event",
        "classDescription": "class contained all basic information/functinality of a config file write event"
    }
