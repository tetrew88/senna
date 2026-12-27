"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileInitialized
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileInitialized, ConfigFileInitialized, EncryptedConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleEvent",
        "event": "encrypted config file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file initialized event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file initialized event"
    }
