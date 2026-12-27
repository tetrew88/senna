"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileTagsEvent
    target = LogFileTarget()
    mothers = (FileTagsEvent, LogFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "logFileTagsEvent",
        "event": "log file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file tags event",
        "classDescription": "class contained all basic information/functinality of a log file tags event"
    }
