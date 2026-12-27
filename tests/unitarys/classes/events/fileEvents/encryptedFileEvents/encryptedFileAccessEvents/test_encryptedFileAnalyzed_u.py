"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileAnalyzed import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileAnalyzed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileAnalyzed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileAnalyzed
    target = EncryptedFileTarget()
    mothers = (EncryptedFileAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "encryptedFileAccessEvent",
        "event": "encrypted file analyzed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file analyzed event",
        "classDescription": "class contained all basic information/functinality of an encrypted file analyzed event"
    }
