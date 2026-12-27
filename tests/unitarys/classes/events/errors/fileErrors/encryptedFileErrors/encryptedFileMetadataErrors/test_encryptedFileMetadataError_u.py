"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.encryptedFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileMetadataError
    target = EncryptedFileTarget()
    mothers = (FileMetadataError, EncryptedFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "encryptedFileMetadataError",
        "event": "encrypted file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted file metadata error",
        "classDescription": "class contained all basic information/functinality of all encrypted file metadata error of the core"
    }
