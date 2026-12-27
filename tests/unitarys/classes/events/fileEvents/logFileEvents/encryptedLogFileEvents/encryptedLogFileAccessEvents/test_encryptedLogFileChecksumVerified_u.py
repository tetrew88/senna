"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedLogFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = EncryptedLogFileChecksumVerified
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileChecksumVerified, LogFileChecksumVerified, EncryptedLogFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "encryptedLogFileAccessEvent",
        "event": "encrypted log file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file checksum verified event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file checksum verified event"
    }
