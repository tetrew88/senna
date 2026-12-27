"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedFileSymlink
    target = EncryptedFileTarget()
    mothers = (FailedCheckFileSymlink, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedFileInformationError",
        "event": "failed check encrypted file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted file symlink error"
    }
