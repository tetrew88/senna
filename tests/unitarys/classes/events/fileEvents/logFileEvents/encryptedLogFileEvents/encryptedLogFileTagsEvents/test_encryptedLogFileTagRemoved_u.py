"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileTagRemoved
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileTagRemoved, LogFileTagRemoved, EncryptedLogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "encryptedLogFileTagsEvent",
        "event": "encrypted log file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file tag removed event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file tag removed event"
    }
