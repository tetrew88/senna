"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileStateChanged
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileStateChanged, ConfigFileStateChanged, EncryptedConfigFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedConfigFileStateEvent",
        "event": "encrypted config file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file state changed event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file state changed event"
    }
