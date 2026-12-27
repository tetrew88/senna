"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileWriteEvents.encryptedConfigFileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileAppended
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileAppended, ConfigFileAppended, EncryptedConfigFileWriteEvent)
    defaultValues = {
        "fileAction": "append",
        "eventType": "encryptedConfigFileWriteEvent",
        "event": "encrypted config file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file appended event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file appended event"
    }
