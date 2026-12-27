"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileInspected
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileInspected, ConfigFileInspected, EncryptedConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "encryptedConfigFileAccessEvent",
        "event": "encrypted config file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file inspected event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file inspected event"
    }
