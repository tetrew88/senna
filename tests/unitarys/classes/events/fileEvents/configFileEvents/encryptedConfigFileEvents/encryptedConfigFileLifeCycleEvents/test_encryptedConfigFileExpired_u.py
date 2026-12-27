"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileExpired
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileExpired, ConfigFileExpired, EncryptedConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleEvent",
        "event": "encrypted config file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file expired event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file expired event"
    }
