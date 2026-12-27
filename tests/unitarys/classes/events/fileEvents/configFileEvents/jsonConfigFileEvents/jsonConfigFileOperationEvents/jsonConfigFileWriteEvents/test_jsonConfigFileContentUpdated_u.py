"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileContentUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileContentUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileContentUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileContentUpdated
    target = JsonConfigFileTarget()
    mothers = (JsonFileContentUpdated, ConfigFileContentUpdated, JsonConfigFileWriteEvent)
    defaultValues = {
        "modifiedKeys": [],
        "fileAction": "update",
        "eventType": "jsonConfigFileWriteEvent",
        "event": "json config file content updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file content updated event",
        "classDescription": "class contained all basic information/functinality of a json config file content updated event"
    }
