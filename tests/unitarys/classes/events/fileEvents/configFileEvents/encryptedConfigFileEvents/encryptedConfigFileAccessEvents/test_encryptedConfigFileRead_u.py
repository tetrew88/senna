"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileRead
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileRead, ConfigFileRead, EncryptedConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedConfigFileAccessEvent",
        "event": "encrypted config file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file read event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file read event"
    }
