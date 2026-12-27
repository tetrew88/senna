"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileManipulationEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileManipulationEvent, ConfigFileManipulationEvent, EncryptedConfigFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "encryptedConfigFileManipulationEvent",
        "event": "encrypted config file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file manipulation event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file manipulation event"
    }
