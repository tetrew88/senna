"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileComparisonEvents.encryptedConfigFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedConfigFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = EncryptedConfigFileEqualityChecked
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileEqualityChecked, ConfigFileEqualityChecked, EncryptedConfigFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedConfigFileComparisonEvent",
        "event": "encrypted config file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file equality checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file equality checked event"
    }
