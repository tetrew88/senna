"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileUnregistered
    target = LogFileTarget()
    mothers = (FileUnregistered, LogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "logFileStorageEvent",
        "event": "log file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file unregistered event",
        "classDescription": "class contained all basic information/functinality of a log file unregistered event"
    }
