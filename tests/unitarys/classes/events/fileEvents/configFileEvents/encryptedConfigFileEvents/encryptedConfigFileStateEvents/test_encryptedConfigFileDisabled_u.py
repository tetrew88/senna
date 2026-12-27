"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileDisabled
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileDisabled, ConfigFileDisabled, EncryptedConfigFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedConfigFileStateEvent",
        "event": "encrypted config file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file disabled event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file disabled event"
    }
