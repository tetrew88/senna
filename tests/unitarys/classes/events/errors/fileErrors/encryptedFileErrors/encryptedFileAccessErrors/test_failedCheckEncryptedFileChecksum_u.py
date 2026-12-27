"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.failedCheckEncryptedFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedFileChecksum
    target = EncryptedFileTarget()
    mothers = (FailedCheckFileChecksum, EncryptedFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "encryptedFileAccessError",
        "event": "failed check encrypted file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted file checksum error"
    }
