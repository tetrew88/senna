"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorTagsErrors.failedRemoveEventMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveEventMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveEventMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveEventMonitorTag
    target = EventMonitorTarget()
    mothers = (FailedRemoveMonitorTag, EventMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "eventMonitorTagsError",
        "event": "failed remove event monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove event monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove event monitor tag error"
    }
