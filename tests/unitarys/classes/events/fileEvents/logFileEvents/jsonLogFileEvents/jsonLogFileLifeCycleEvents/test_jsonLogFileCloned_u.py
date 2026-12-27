"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_jsonLogFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = JsonLogFileCloned
    target = JsonLogFileTarget()
    mothers = (JsonFileCloned, LogFileCloned, JsonLogFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "jsonLogFileLifeCycleEvent",
        "event": "json log file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file cloned event",
        "classDescription": "class contained all basic information/functinality of a json log file cloned event"
    }
