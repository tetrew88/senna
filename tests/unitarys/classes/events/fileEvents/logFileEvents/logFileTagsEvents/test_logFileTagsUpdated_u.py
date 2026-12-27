"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileTagsUpdated
    target = LogFileTarget()
    mothers = (FileTagsUpdated, LogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "logFileTagsEvent",
        "event": "log file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file tags updated event",
        "classDescription": "class contained all basic information/functinality of a log file tags updated event"
    }
