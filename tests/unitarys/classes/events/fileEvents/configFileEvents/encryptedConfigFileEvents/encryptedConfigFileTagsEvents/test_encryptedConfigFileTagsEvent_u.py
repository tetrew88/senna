"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileTagsEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileTagsEvent, ConfigFileTagsEvent, EncryptedConfigFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "encryptedConfigFileTagsEvent",
        "event": "encrypted config file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file tags event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file tags event"
    }
