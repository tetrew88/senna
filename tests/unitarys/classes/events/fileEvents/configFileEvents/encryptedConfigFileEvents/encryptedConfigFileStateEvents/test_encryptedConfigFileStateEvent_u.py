"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileStateEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileStateEvent, ConfigFileStateEvent, EncryptedConfigFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedConfigFileStateEvent",
        "event": "encrypted config file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file state event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file state event"
    }
