"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorTagsErrors.failedUpdateEventMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventMonitorTags
    target = EventMonitorTarget()
    mothers = (FailedUpdateMonitorTags, EventMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "eventMonitorTagsError",
        "event": "failed update event monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update event monitor tags error"
    }
