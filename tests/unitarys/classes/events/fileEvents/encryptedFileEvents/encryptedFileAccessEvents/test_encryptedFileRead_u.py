"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileRead
    target = EncryptedFileTarget()
    mothers = (FileRead, EncryptedFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedFileAccessEvent",
        "event": "encrypted file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file read event",
        "classDescription": "class contained all basic information/functinality of an encrypted file read event"
    }
