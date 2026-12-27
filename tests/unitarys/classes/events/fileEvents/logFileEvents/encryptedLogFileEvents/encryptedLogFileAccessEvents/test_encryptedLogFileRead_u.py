"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileRead
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileRead, LogFileRead, EncryptedLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedLogFileAccessEvent",
        "event": "encrypted log file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file read event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file read event"
    }
