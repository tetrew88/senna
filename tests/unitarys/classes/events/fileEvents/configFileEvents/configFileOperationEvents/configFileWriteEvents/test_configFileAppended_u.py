"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileWriteEvents.configFileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileAppended
    target = ConfigFileTarget()
    mothers = (FileAppended, ConfigFileWriteEvent)
    defaultValues = {
        "fileAction": "append",
        "eventType": "configFileWriteEvent",
        "event": "config file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file appended event",
        "classDescription": "class contained all basic information/functinality of a config file appended event"
    }
