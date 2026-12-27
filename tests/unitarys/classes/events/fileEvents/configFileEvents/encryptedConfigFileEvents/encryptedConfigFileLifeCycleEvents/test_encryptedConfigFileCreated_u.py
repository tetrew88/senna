"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileCreated
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileCreated, ConfigFileCreated, EncryptedConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleEvent",
        "event": "encrypted config file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file created event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file created event"
    }
