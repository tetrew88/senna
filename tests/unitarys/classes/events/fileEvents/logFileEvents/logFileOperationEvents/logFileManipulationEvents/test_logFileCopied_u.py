"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileCopied
    target = LogFileTarget()
    mothers = (FileCopied, LogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "logFileManipulationEvent",
        "event": "log file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file copied event",
        "classDescription": "class contained all basic information/functinality of a log file copied event"
    }
