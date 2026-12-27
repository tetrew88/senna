"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileChecksumComputed
    target = EncryptedFileTarget()
    mothers = (FileChecksumComputed, EncryptedFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "encryptedFileAccessEvent",
        "event": "encrypted file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file checksum computed event",
        "classDescription": "class contained all basic information/functinality of an encrypted file checksum computed event"
    }
