"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileChecksumComputed
    target = LogFileTarget()
    mothers = (FileChecksumComputed, LogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "logFileAccessEvent",
        "event": "log file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file checksum computed event",
        "classDescription": "class contained all basic information/functinality of a log file checksum computed event"
    }
