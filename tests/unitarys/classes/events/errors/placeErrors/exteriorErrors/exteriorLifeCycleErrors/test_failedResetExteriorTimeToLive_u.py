"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedResetExteriorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetExteriorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetExteriorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetExteriorTimeToLive
    target = ExteriorTarget()
    mothers = (FailedResetPlaceTimeToLive, ExteriorLifeCycleError)
    defaultValues = {
        "eventType": "exteriorLifeCycleError",
        "event": "failed reset exterior time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset exterior time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset exterior time to live error"
    }