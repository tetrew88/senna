"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.failedUpdatePlaceMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceMonitorTags
    target = PlaceMonitorTarget()
    mothers = (FailedUpdateMonitorTags, PlaceMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "placeMonitorTagsError",
        "event": "failed update place monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update place monitor tags error"
    }