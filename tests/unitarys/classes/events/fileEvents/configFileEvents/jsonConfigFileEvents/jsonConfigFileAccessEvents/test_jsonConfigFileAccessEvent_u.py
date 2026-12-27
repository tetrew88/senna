"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileAccessEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileAccessEvent, ConfigFileAccessEvent, JsonConfigFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonConfigFileAccessEvent",
        "event": "json config file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file access event",
        "classDescription": "class contained all basic information/functinality of a json config file access event"
    }
