"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileUpdated
    target = JsonLogFileTarget()
    mothers = (JsonFileUpdated, LogFileUpdated, JsonLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleEvent",
        "event": "json log file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file updated event",
        "classDescription": "class contained all basic information/functinality of a json log file updated event"
    }
