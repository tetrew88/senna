"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_logFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the LogFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = LogFileCloned
    target = LogFileTarget()
    mothers = (FileCloned, LogFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "logFileLifeCycleEvent",
        "event": "log file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file cloned event",
        "classDescription": "class contained all basic information/functinality of a log file cloned event"
    }
