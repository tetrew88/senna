"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileAccessDenied
    target = EncryptedFileTarget()
    mothers = (FileAccessDenied, EncryptedFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedFileAccessError",
        "event": "encrypted file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of encrypted file access denied error",
        "classDescription": "class contained all basic information/functinality of an encrypted file access denied error"
    }
