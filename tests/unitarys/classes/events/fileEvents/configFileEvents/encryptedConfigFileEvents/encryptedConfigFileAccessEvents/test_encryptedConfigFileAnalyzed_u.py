"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileAnalyzed import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileAnalyzed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileAnalyzed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileAnalyzed
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileAnalyzed, EncryptedConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "encryptedConfigFileAccessEvent",
        "event": "encrypted config file analyzed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file analyzed event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file analyzed event"
    }
