"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.placeMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorTagsError
    target = PlaceMonitorTarget()
    mothers = (MonitorTagsError, PlaceMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "placeMonitorTagsError",
        "event": "place monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place monitor tags error",
        "classDescription": "class contained all basic information/functinality of a place monitor tags error"
    }