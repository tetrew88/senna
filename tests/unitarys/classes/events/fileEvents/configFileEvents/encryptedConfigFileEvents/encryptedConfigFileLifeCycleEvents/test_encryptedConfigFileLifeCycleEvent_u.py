"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileLifeCycleEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileLifeCycleEvent, ConfigFileLifeCycleEvent, EncryptedConfigFileEvent)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleEvent",
        "event": "encrypted config file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file life cycle event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file life cycle event"
    }
