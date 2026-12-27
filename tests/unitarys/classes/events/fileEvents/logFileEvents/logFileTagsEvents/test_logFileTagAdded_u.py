"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileTagAdded
    target = LogFileTarget()
    mothers = (FileTagAdded, LogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "logFileTagsEvent",
        "event": "log file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file tag added event",
        "classDescription": "class contained all basic information/functinality of a log file tag added event"
    }
