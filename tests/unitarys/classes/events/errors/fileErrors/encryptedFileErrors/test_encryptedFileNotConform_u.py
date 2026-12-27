"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileNotConform
    target = EncryptedFileTarget()
    mothers = (FileNotConform, EncryptedFileError)
    defaultValues = {
        "eventType": "encryptedFileError",
        "event": "encrypted file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of encrypted file not conform error",
        "classDescription": "class contained all basic information/functinality of an encrypted file not conform error"
    }
