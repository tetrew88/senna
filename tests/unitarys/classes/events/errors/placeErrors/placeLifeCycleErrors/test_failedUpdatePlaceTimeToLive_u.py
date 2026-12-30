"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedUpdatePlaceTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceTimeToLive
    target = PlaceTarget()
    mothers = (PlaceLifeCycleError,)
    defaultValues = {
        "eventType": "placeLifeCycleError",
        "event": "failed update place time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update place time to live error"
    }