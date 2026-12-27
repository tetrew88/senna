"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedConfigFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = EncryptedConfigFileCloned
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileCloned, ConfigFileCloned, EncryptedConfigFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "encryptedConfigFileLifeCycleEvent",
        "event": "encrypted config file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file cloned event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file cloned event"
    }
