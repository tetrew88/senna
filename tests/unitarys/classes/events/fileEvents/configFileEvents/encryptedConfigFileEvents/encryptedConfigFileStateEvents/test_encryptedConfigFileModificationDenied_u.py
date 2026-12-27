"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileModificationDenied
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileModificationDenied, ConfigFileModificationDenied, EncryptedConfigFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "encryptedConfigFileStateEvent",
        "event": "encrypted config file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of encrypted config file modification denied event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file modification denied event"
    }
