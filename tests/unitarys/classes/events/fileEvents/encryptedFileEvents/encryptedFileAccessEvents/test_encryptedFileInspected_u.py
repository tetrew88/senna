"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileInspected
    target = EncryptedFileTarget()
    mothers = (FileInspected, EncryptedFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "encryptedFileAccessEvent",
        "event": "encrypted file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file inspected event",
        "classDescription": "class contained all basic information/functinality of an encrypted file inspected event"
    }
