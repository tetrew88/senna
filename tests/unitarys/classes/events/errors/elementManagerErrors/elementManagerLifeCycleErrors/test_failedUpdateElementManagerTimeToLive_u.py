"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedUpdateElementManagerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementManagerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementManagerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementManagerTimeToLive
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleError,)
    defaultValues = {
        "eventType": "elementManagerLifeCycleError",
        "event": "failed update element manager time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element manager time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update element manager time to live error"
    }