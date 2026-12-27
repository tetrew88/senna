"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileContentUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileContentUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileContentUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileContentUpdated
    target = JsonFileTarget()
    mothers = (JsonFileWriteEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "fileAction": "update",
        "eventType": "jsonFileWriteEvent",
        "event": "json file content updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file content updated event",
        "classDescription": "class contained all basic information/functinality of a json file content updated event"
    }
