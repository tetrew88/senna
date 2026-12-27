"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileTagsEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileTagsEvent, LogFileTagsEvent, EncryptedLogFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "encryptedLogFileTagsEvent",
        "event": "encrypted log file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file tags event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file tags event"
    }
