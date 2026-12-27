"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileWriteEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileWriteEvent, ConfigFileWriteEvent, JsonConfigFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonConfigFileWriteEvent",
        "event": "json config file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file write event",
        "classDescription": "class contained all basic information/functinality of a json config file write event"
    }
