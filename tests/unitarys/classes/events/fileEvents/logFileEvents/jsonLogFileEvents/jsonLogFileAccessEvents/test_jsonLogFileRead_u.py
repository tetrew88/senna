"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileRead
    target = JsonLogFileTarget()
    mothers = (JsonFileRead, LogFileRead, JsonLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonLogFileAccessEvent",
        "event": "json log file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file read event",
        "classDescription": "class contained all basic information/functinality of a json log file read event"
    }
