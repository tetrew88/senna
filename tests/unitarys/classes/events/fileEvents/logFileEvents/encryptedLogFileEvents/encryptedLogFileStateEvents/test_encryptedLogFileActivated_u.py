"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileActivated
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileActivated, LogFileActivated, EncryptedLogFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedLogFileStateEvent",
        "event": "encrypted log file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file activated event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file activated event"
    }
