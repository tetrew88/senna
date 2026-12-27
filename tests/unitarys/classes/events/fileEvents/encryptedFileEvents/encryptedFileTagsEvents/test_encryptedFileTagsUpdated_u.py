"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileTagsUpdated
    target = EncryptedFileTarget()
    mothers = (FileTagsUpdated, EncryptedFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "encryptedFileTagsEvent",
        "event": "encrypted file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file tags updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted file tags updated event"
    }
