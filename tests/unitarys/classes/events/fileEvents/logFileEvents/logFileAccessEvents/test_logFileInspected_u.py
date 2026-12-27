"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileInspected
    target = LogFileTarget()
    mothers = (FileInspected, LogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "logFileAccessEvent",
        "event": "log file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file inspected event",
        "classDescription": "class contained all basic information/functinality of a log file inspected event"
    }
