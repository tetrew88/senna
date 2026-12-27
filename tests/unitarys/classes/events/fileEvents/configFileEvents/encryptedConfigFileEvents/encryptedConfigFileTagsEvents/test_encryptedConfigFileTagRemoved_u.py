"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileTagRemoved
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileTagRemoved, ConfigFileTagRemoved, EncryptedConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "encryptedConfigFileTagsEvent",
        "event": "encrypted config file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file tag removed event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file tag removed event"
    }
