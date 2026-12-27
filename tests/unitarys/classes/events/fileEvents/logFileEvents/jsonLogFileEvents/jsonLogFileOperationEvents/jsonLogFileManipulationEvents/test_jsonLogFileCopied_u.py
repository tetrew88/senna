"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileCopied
    target = JsonLogFileTarget()
    mothers = (JsonFileCopied, LogFileCopied, JsonLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "jsonLogFileManipulationEvent",
        "event": "json log file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file copied event",
        "classDescription": "class contained all basic information/functinality of a json log file copied event"
    }
