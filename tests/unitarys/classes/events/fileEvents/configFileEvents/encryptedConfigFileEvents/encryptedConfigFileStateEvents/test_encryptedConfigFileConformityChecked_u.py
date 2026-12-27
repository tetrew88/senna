"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileConformityChecked
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileConformityChecked, ConfigFileConformityChecked, EncryptedConfigFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedConfigFileStateEvent",
        "event": "encrypted config file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file conformity checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file conformity checked event"
    }
