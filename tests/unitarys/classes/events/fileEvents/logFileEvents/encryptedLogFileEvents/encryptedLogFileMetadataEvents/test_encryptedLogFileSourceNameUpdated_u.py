"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileSourceNameUpdated
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileSourceNameUpdated, LogFileSourceNameUpdated, EncryptedLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "encryptedLogFileMetadataEvent",
        "event": "encrypted log file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file source name updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file source name updated event"
    }
