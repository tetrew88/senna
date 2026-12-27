"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileLoaded
    target = LogFileTarget()
    mothers = (FileLoaded, LogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "logFileStorageEvent",
        "event": "log file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file loaded event",
        "classDescription": "class contained all basic information/functinality of a log file loaded event"
    }
