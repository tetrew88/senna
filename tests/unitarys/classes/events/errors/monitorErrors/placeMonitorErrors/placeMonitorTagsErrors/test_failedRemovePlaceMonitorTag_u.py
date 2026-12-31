"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.failedRemovePlaceMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemovePlaceMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemovePlaceMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemovePlaceMonitorTag
    target = PlaceMonitorTarget()
    mothers = (FailedRemoveMonitorTag, PlaceMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "placeMonitorTagsError",
        "event": "failed remove place monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove place monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove place monitor tag error"
    }