"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileChecksumComputed
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileChecksumComputed, LogFileChecksumComputed, EncryptedLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "encryptedLogFileAccessEvent",
        "event": "encrypted log file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file checksum computed event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file checksum computed event"
    }
