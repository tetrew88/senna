"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileConformityChecked
    target = EncryptedFileTarget()
    mothers = (FileConformityChecked, EncryptedFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedFileStateEvent",
        "event": "encrypted file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file conformity checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted file conformity checked event"
    }
