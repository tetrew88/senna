"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileUnregistered
    target = BytesLogFileTarget()
    mothers = (BytesFileUnregistered, LogFileUnregistered, BytesLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "bytesLogFileStorageEvent",
        "event": "bytes log file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file unregistered event",
        "classDescription": "class contained all basic information/functinality of a bytes log file unregistered event"
    }
