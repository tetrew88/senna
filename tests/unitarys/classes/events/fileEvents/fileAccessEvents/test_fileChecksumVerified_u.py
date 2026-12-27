"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_fileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the FileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = FileChecksumVerified
    target = FileTarget()
    mothers = (FileAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "fileAccessEvent",
        "event": "file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file checksum verified event",
        "classDescription": "class contained all basic information/functinality of a file checksum verified event"
    }
