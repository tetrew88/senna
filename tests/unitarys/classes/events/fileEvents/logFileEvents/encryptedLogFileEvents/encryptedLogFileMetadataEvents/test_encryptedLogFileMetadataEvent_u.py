"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileMetadataEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileMetadataEvent, LogFileMetadataEvent, EncryptedLogFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "encryptedLogFileMetadataEvent",
        "event": "encrypted log file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file metadata event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file metadata event"
    }
