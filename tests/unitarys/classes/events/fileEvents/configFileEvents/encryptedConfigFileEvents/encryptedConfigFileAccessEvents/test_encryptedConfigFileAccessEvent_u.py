"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileAccessEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileAccessEvent, ConfigFileAccessEvent, EncryptedConfigFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedConfigFileAccessEvent",
        "event": "encrypted config file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file access event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file access event"
    }
