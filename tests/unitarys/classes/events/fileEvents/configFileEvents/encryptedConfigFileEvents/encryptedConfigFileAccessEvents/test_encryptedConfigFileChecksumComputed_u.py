"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileChecksumComputed
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileChecksumComputed, ConfigFileChecksumComputed, EncryptedConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "encryptedConfigFileAccessEvent",
        "event": "encrypted config file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file checksum computed event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file checksum computed event"
    }
