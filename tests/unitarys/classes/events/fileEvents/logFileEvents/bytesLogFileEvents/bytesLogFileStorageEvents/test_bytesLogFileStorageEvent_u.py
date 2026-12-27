"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileStorageEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileStorageEvent, LogFileStorageEvent, BytesLogFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "bytesLogFileStorageEvent",
        "event": "bytes log file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file storage event",
        "classDescription": "class contained all basic information/functinality of a bytes log file storage event"
    }
