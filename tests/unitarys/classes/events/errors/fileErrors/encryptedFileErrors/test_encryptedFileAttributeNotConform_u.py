"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileAttributeNotConform
    target = EncryptedFileTarget()
    mothers = (FileAttributeNotConform, EncryptedFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "encryptedFileError",
        "event": "encrypted file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of encrypted file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an encrypted file attribute not conform error"
    }
