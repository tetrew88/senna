"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.encryptedFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileTagsError
    target = EncryptedFileTarget()
    mothers = (FileTagsError, EncryptedFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "encryptedFileTagsError",
        "event": "encrypted file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted file tags error",
        "classDescription": "class contained all basic information/functinality of all encrypted file tags error of the core"
    }
