"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileWritten
    target = JsonConfigFileTarget()
    mothers = (JsonFileWritten, ConfigFileWritten, JsonConfigFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "jsonConfigFileWriteEvent",
        "event": "json config file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file written event",
        "classDescription": "class contained all basic information/functinality of a json config file written event"
    }
