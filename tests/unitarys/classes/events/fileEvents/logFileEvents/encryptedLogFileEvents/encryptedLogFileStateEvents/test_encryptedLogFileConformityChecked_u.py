"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileConformityChecked
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileConformityChecked, LogFileConformityChecked, EncryptedLogFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedLogFileStateEvent",
        "event": "encrypted log file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file conformity checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file conformity checked event"
    }
