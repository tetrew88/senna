"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileAnalyzed import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileAnalyzed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileAnalyzed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileAnalyzed
    target = JsonLogFileTarget()
    mothers = (LogFileAnalyzed, JsonLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "jsonLogFileAccessEvent",
        "event": "json log file analyzed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file analyzed event",
        "classDescription": "class contained all basic information/functinality of a json log file analyzed event"
    }
