"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileEvent, ConfigFileEvent)
    defaultValues = {
        "eventType": "encryptedConfigFileEvent",
        "event": "encrypted config file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file event",
        "classDescription": "class contained all basic information/functinality of all encrypted config file event of the core"
    }
