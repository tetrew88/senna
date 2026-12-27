"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileRead
    target = LogFileTarget()
    mothers = (FileRead, LogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "logFileAccessEvent",
        "event": "log file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file read event",
        "classDescription": "class contained all basic information/functinality of a log file read event"
    }
