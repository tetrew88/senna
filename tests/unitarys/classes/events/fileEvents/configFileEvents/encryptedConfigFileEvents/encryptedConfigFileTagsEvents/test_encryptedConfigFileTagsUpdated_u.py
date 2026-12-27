"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileTagsUpdated
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileTagsUpdated, ConfigFileTagsUpdated, EncryptedConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "encryptedConfigFileTagsEvent",
        "event": "encrypted config file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file tags updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file tags updated event"
    }
