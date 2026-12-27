"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFilePathUpdated
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFilePathUpdated, LogFilePathUpdated, EncryptedLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "encryptedLogFileMetadataEvent",
        "event": "encrypted log file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file path updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file path updated event"
    }
