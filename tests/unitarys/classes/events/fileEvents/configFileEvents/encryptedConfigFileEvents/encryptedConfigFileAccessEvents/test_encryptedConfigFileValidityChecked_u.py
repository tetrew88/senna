"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileValidityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileValidityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileValidityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileValidityChecked
    target = EncryptedConfigFileTarget()
    mothers = (ConfigFileValidityChecked, EncryptedConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileAccessEvent",
        "event": "encrypted config file validity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file validity checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file validity checked event"
    }
