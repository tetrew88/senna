"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileTagRemoved
    target = EncryptedFileTarget()
    mothers = (FileTagRemoved, EncryptedFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "encryptedFileTagsEvent",
        "event": "encrypted file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file tag removed event",
        "classDescription": "class contained all basic information/functinality of an encrypted file tag removed event"
    }
