"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileDescriptionUpdated
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileDescriptionUpdated, LogFileDescriptionUpdated, EncryptedLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "encryptedLogFileMetadataEvent",
        "event": "encrypted log file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file description updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file description updated event"
    }
