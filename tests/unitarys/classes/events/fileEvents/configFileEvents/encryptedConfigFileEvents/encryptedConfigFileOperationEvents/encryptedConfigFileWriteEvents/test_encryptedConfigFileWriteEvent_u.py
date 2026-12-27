"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileWriteEvents.encryptedConfigFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileWriteEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileWriteEvent, ConfigFileWriteEvent, EncryptedConfigFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedConfigFileWriteEvent",
        "event": "encrypted config file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file write event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file write event"
    }
