"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileDeleted
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileDeleted, ConfigFileDeleted, EncryptedConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "encryptedConfigFileManipulationEvent",
        "event": "encrypted config file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file deleted event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file deleted event"
    }
