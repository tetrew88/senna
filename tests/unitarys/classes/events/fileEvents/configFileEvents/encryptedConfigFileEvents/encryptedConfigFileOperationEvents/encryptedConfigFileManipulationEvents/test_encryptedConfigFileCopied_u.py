"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileCopied
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileCopied, ConfigFileCopied, EncryptedConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "encryptedConfigFileManipulationEvent",
        "event": "encrypted config file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file copied event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file copied event"
    }
