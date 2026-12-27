"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileSourceNameUpdated
    target = EncryptedFileTarget()
    mothers = (FileSourceNameUpdated, EncryptedFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "encryptedFileMetadataEvent",
        "event": "encrypted file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file source name updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted file source name updated event"
    }
