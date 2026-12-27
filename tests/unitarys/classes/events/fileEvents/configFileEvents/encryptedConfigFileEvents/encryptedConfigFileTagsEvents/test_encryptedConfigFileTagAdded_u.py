"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileTagAdded
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileTagAdded, ConfigFileTagAdded, EncryptedConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "encryptedConfigFileTagsEvent",
        "event": "encrypted config file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file tag added event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file tag added event"
    }
