"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.failedAddPlaceMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddPlaceMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddPlaceMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddPlaceMonitorTag
    target = PlaceMonitorTarget()
    mothers = (FailedAddMonitorTag, PlaceMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "placeMonitorTagsError",
        "event": "failed add place monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add place monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add place monitor tag error"
    }