"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedUpdateExteriorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExteriorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExteriorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExteriorTimeToLive
    target = ExteriorTarget()
    mothers = (FailedUpdatePlaceTimeToLive, ExteriorLifeCycleError)
    defaultValues = {
        "eventType": "exteriorLifeCycleError",
        "event": "failed update exterior time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update exterior time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update exterior time to live error"
    }