"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileRenamed
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileRenamed, ConfigFileRenamed, EncryptedConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "encryptedConfigFileManipulationEvent",
        "event": "encrypted config file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file renamed event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file renamed event"
    }
