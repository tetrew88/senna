"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_bytesLogFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = BytesLogFileChecksumVerified
    target = BytesLogFileTarget()
    mothers = (BytesFileChecksumVerified, LogFileChecksumVerified, BytesLogFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "bytesLogFileAccessEvent",
        "event": "bytes log file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file checksum verified event",
        "classDescription": "class contained all basic information/functinality of a bytes log file checksum verified event"
    }
