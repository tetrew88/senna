"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileRotated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileRotated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileRotated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileRotated
    target = JsonLogFileTarget()
    mothers = (LogFileRotated, JsonLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rotate",
        "eventType": "jsonLogFileManipulationEvent",
        "event": "json log file rotated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file rotated event",
        "classDescription": "class contained all basic information/functinality of a json log file rotated event"
    }
