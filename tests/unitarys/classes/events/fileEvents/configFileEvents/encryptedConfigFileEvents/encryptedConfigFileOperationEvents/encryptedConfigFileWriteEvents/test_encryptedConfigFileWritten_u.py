"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileWriteEvents.encryptedConfigFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileWritten
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileWritten, ConfigFileWritten, EncryptedConfigFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "encryptedConfigFileWriteEvent",
        "event": "encrypted config file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file written event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file written event"
    }
