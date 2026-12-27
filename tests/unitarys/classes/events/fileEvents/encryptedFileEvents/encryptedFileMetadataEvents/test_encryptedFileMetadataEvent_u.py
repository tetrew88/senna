"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileMetadataEvent
    target = EncryptedFileTarget()
    mothers = (FileMetadataEvent, EncryptedFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "encryptedFileMetadataEvent",
        "event": "encrypted file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file metadata event",
        "classDescription": "class contained all basic information/functinality of an encrypted file metadata event"
    }
