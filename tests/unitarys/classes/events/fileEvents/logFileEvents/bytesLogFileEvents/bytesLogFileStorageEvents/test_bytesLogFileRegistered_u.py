"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileRegistered
    target = BytesLogFileTarget()
    mothers = (BytesFileRegistered, LogFileRegistered, BytesLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "bytesLogFileStorageEvent",
        "event": "bytes log file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file registered event",
        "classDescription": "class contained all basic information/functinality of a bytes log file registered event"
    }
