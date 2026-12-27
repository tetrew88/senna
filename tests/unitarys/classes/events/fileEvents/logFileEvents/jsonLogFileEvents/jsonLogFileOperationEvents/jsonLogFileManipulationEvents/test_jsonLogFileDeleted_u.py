"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileDeleted
    target = JsonLogFileTarget()
    mothers = (JsonFileDeleted, LogFileDeleted, JsonLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "jsonLogFileManipulationEvent",
        "event": "json log file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file deleted event",
        "classDescription": "class contained all basic information/functinality of a json log file deleted event"
    }
