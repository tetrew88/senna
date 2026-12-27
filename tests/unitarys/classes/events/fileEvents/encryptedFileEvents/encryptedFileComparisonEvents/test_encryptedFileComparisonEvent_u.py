"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileComparisonEvents.encryptedFileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedFileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = EncryptedFileComparisonEvent
    target = EncryptedFileTarget()
    mothers = (FileComparisonEvent, EncryptedFileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedFileComparisonEvent",
        "event": "encrypted file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file comparison event",
        "classDescription": "class contained all basic information/functinality of an encrypted file comparison event"
    }
