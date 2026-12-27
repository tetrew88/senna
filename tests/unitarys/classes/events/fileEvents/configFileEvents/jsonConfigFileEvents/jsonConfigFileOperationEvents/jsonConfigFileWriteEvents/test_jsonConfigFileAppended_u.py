"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileAppended
    target = JsonConfigFileTarget()
    mothers = (JsonFileAppended, ConfigFileAppended, JsonConfigFileWriteEvent)
    defaultValues = {
        "fileAction": "append",
        "eventType": "jsonConfigFileWriteEvent",
        "event": "json config file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file appended event",
        "classDescription": "class contained all basic information/functinality of a json config file appended event"
    }
