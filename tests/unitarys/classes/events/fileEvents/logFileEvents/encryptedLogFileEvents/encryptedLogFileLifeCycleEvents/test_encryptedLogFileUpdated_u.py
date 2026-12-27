"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileUpdated
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileUpdated, LogFileUpdated, EncryptedLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleEvent",
        "event": "encrypted log file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file updated event"
    }
