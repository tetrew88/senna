"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorTagsErrors.failedAddEventMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddEventMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddEventMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddEventMonitorTag
    target = EventMonitorTarget()
    mothers = (FailedAddMonitorTag, EventMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "eventMonitorTagsError",
        "event": "failed add event monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add event monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add event monitor tag error"
    }
