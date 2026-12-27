"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileDescriptionUpdated
    target = EncryptedFileTarget()
    mothers = (FileDescriptionUpdated, EncryptedFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "encryptedFileMetadataEvent",
        "event": "encrypted file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file description updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted file description updated event"
    }
