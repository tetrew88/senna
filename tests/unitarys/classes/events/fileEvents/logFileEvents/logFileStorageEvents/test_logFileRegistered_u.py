"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileRegistered
    target = LogFileTarget()
    mothers = (FileRegistered, LogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "logFileStorageEvent",
        "event": "log file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file registered event",
        "classDescription": "class contained all basic information/functinality of a log file registered event"
    }
