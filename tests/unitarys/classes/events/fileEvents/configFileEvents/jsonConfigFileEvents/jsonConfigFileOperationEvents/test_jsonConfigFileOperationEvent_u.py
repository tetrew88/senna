"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileOperationEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileOperationEvent, ConfigFileOperationEvent, JsonConfigFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonConfigFileOperationEvent",
        "event": "json config file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file operation event",
        "classDescription": "class contained all basic information/functinality of all json config file operation event of the core"
    }
