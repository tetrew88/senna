"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileComparisonEvents.encryptedConfigFileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedConfigFileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = EncryptedConfigFileComparisonEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileComparisonEvent, ConfigFileComparisonEvent, EncryptedConfigFileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedConfigFileComparisonEvent",
        "event": "encrypted config file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file comparison event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file comparison event"
    }
