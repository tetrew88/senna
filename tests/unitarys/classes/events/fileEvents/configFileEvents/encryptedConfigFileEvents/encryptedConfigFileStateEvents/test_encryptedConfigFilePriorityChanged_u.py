"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFilePriorityChanged
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFilePriorityChanged, ConfigFilePriorityChanged, EncryptedConfigFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "encryptedConfigFileStateEvent",
        "event": "encrypted config file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file priority changed event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file priority changed event"
    }
