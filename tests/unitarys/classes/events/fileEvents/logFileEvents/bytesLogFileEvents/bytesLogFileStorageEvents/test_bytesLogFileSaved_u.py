"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileSaved
    target = BytesLogFileTarget()
    mothers = (BytesFileSaved, LogFileSaved, BytesLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "bytesLogFileStorageEvent",
        "event": "bytes log file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file saved event",
        "classDescription": "class contained all basic information/functinality of a bytes log file saved event"
    }
