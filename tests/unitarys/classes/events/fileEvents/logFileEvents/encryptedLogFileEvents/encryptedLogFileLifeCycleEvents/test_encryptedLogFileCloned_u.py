"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedLogFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = EncryptedLogFileCloned
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileCloned, LogFileCloned, EncryptedLogFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "encryptedLogFileLifeCycleEvent",
        "event": "encrypted log file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file cloned event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file cloned event"
    }
