"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileMoved
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileMoved, ConfigFileMoved, EncryptedConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "encryptedConfigFileManipulationEvent",
        "event": "encrypted config file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file moved event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file moved event"
    }
