"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileLocked
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileLocked, ConfigFileLocked, EncryptedConfigFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedConfigFileStateEvent",
        "event": "encrypted config file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file locked event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file locked event"
    }
