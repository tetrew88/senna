"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileSaved
    target = LogFileTarget()
    mothers = (FileSaved, LogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "logFileStorageEvent",
        "event": "log file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file saved event",
        "classDescription": "class contained all basic information/functinality of a log file saved event"
    }
