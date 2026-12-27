"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileValidityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileValidityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileValidityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileValidityChecked
    target = LogFileTarget()
    mothers = (LogFileAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "logFileAccessEvent",
        "event": "log file validity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file validity checked event",
        "classDescription": "class contained all basic information/functinality of a log file validity checked event"
    }
