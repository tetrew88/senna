"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileCompletenessChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileCompletenessChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileCompletenessChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileCompletenessChecked
    target = EncryptedConfigFileTarget()
    mothers = (ConfigFileCompletenessChecked, EncryptedConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileAccessEvent",
        "event": "encrypted config file completeness checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file completeness checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file completeness checked event"
    }
