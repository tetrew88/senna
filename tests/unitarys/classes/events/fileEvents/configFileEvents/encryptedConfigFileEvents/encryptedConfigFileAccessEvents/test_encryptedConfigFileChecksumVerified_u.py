"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedConfigFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = EncryptedConfigFileChecksumVerified
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileChecksumVerified, ConfigFileChecksumVerified, EncryptedConfigFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "encryptedConfigFileAccessEvent",
        "event": "encrypted config file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file checksum verified event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file checksum verified event"
    }
