"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.encryptedLogFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileMetadataError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileMetadataError, LogFileMetadataError, EncryptedLogFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "encryptedLogFileMetadataError",
        "event": "encrypted log file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted log file metadata error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file metadata error of the core"
    }
