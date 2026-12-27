"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileOperationEvent
    target = ConfigFileTarget()
    mothers = (FileOperationEvent, ConfigFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "configFileOperationEvent",
        "event": "config file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file operation event",
        "classDescription": "class contained all basic information/functinality of all config file operation event of the core"
    }
