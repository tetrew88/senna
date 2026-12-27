"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileAnalyzed import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileAnalyzed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileAnalyzed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileAnalyzed
    target = LogFileTarget()
    mothers = (LogFileAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "logFileAccessEvent",
        "event": "log file analyzed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file analyzed event",
        "classDescription": "class contained all basic information/functinality of a log file analyzed event"
    }
