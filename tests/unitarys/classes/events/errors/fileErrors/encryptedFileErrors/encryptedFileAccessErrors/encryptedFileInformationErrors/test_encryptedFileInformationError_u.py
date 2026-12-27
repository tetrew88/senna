"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.encryptedFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileInformationError
    target = EncryptedFileTarget()
    mothers = (FileInformationError, EncryptedFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "encrypted file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted file information error",
        "classDescription": "class contained all basic information/functinality of an encrypted file information error"
    }
