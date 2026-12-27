"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileComparisonEvents.encryptedFileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedFileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = EncryptedFileDiffChecked
    target = EncryptedFileTarget()
    mothers = (FileDiffChecked, EncryptedFileComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedFileComparisonEvent",
        "event": "encrypted file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file diff checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted file diff checked event"
    }
