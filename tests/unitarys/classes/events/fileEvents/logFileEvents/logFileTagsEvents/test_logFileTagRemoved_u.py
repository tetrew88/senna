"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileTagRemoved
    target = LogFileTarget()
    mothers = (FileTagRemoved, LogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "logFileTagsEvent",
        "event": "log file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file tag removed event",
        "classDescription": "class contained all basic information/functinality of a log file tag removed event"
    }
