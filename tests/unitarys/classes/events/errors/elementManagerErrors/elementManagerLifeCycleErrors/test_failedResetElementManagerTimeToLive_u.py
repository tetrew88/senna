"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedResetElementManagerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetElementManagerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetElementManagerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetElementManagerTimeToLive
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleError,)
    defaultValues = {
        "eventType": "elementManagerLifeCycleError",
        "event": "failed reset element manager time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset element manager time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset element manager time to live error"
    }