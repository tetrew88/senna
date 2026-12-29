"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorTagsErrors.eventMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorTagsError
    target = EventMonitorTarget()
    mothers = (MonitorTagsError, EventMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "eventMonitorTagsError",
        "event": "event monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event monitor tags error",
        "classDescription": "class contained all basic information/functinality of an event monitor tags error"
    }
