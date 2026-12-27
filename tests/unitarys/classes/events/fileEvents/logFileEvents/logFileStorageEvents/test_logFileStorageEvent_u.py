"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileStorageEvent
    target = LogFileTarget()
    mothers = (FileStorageEvent, LogFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "logFileStorageEvent",
        "event": "log file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file storage event",
        "classDescription": "class contained all basic information/functinality of a log file storage event"
    }
