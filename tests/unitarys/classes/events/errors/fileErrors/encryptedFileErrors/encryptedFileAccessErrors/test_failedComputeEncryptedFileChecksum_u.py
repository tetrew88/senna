"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.failedComputeEncryptedFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeEncryptedFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeEncryptedFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeEncryptedFileChecksum
    target = EncryptedFileTarget()
    mothers = (FailedComputeFileChecksum, EncryptedFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "encryptedFileAccessError",
        "event": "failed compute encrypted file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute encrypted file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute encrypted file checksum error"
    }
