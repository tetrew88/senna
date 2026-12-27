"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileWriteEvents.configFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileWritten
    target = ConfigFileTarget()
    mothers = (FileWritten, ConfigFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "configFileWriteEvent",
        "event": "config file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file written event",
        "classDescription": "class contained all basic information/functinality of a config file written event"
    }
