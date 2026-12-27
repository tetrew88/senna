"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_logFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the LogFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = LogFileChecksumVerified
    target = LogFileTarget()
    mothers = (FileChecksumVerified, LogFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "logFileAccessEvent",
        "event": "log file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file checksum verified event",
        "classDescription": "class contained all basic information/functinality of a log file checksum verified event"
    }
