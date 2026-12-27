"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileOperationEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileOperationEvent, ConfigFileOperationEvent, EncryptedConfigFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedConfigFileOperationEvent",
        "event": "encrypted config file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file operation event",
        "classDescription": "class contained all basic information/functinality of all encrypted config file operation event of the core"
    }
