"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileModificationDenied
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileModificationDenied, LogFileModificationDenied, EncryptedLogFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "encryptedLogFileStateEvent",
        "event": "encrypted log file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of encrypted log file modification denied event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file modification denied event"
    }
