"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_bytesFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the BytesFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = BytesFileChecksumVerified
    target = BytesFileTarget()
    mothers = (FileChecksumVerified, BytesFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "bytesFileAccessEvent",
        "event": "bytes file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file checksum verified event",
        "classDescription": "class contained all basic information/functinality of a bytes file checksum verified event"
    }
