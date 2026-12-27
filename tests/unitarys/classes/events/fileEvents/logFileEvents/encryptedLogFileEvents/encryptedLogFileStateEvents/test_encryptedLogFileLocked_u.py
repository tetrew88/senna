"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileLocked
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileLocked, LogFileLocked, EncryptedLogFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedLogFileStateEvent",
        "event": "encrypted log file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file locked event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file locked event"
    }
