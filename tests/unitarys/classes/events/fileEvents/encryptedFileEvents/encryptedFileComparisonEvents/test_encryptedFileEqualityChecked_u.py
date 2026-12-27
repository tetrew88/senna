"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileComparisonEvents.encryptedFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = EncryptedFileEqualityChecked
    target = EncryptedFileTarget()
    mothers = (FileEqualityChecked, EncryptedFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedFileComparisonEvent",
        "event": "encrypted file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file equality checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted file equality checked event"
    }
