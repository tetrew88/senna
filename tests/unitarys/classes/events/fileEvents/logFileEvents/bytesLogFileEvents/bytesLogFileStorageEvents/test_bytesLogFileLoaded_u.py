"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileLoaded
    target = BytesLogFileTarget()
    mothers = (BytesFileLoaded, LogFileLoaded, BytesLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "bytesLogFileStorageEvent",
        "event": "bytes log file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file loaded event",
        "classDescription": "class contained all basic information/functinality of a bytes log file loaded event"
    }
