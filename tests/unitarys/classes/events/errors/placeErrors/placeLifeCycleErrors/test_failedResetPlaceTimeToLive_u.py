"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedResetPlaceTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetPlaceTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetPlaceTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetPlaceTimeToLive
    target = PlaceTarget()
    mothers = (PlaceLifeCycleError,)
    defaultValues = {
        "eventType": "placeLifeCycleError",
        "event": "failed reset place time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset place time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset place time to live error"
    }