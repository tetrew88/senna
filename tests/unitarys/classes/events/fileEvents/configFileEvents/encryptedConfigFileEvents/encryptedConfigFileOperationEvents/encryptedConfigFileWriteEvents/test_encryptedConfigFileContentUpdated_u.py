"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileWriteEvents.encryptedConfigFileContentUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileContentUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileContentUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileContentUpdated
    target = EncryptedConfigFileTarget()
    mothers = (ConfigFileContentUpdated, EncryptedConfigFileWriteEvent)
    defaultValues = {
        "modifiedKeys": [],
        "fileAction": "update",
        "eventType": "encryptedConfigFileWriteEvent",
        "event": "encrypted config file content updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file content updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file content updated event"
    }
