"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileTagAdded
    target = EncryptedFileTarget()
    mothers = (FileTagAdded, EncryptedFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "encryptedFileTagsEvent",
        "event": "encrypted file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file tag added event",
        "classDescription": "class contained all basic information/functinality of an encrypted file tag added event"
    }
