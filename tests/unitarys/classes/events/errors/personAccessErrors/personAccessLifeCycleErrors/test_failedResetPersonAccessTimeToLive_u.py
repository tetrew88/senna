"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedResetPersonAccessTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetPersonAccessTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetPersonAccessTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetPersonAccessTimeToLive
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleError,)
    defaultValues = {
        "eventType": "personAccessLifeCycleError",
        "event": "failed reset person access time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset person access time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset person access time to live error"
    }
