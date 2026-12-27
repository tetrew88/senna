"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileActivated
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileActivated, ConfigFileActivated, EncryptedConfigFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedConfigFileStateEvent",
        "event": "encrypted config file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file activated event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file activated event"
    }
