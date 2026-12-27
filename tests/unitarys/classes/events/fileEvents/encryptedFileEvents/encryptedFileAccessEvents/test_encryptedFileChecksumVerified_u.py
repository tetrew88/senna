"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = EncryptedFileChecksumVerified
    target = EncryptedFileTarget()
    mothers = (FileChecksumVerified, EncryptedFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "encryptedFileAccessEvent",
        "event": "encrypted file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file checksum verified event",
        "classDescription": "class contained all basic information/functinality of an encrypted file checksum verified event"
    }
