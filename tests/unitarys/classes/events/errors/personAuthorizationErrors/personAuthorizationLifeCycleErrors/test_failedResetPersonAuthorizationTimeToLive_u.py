"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedResetPersonAuthorizationTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetPersonAuthorizationTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetPersonAuthorizationTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetPersonAuthorizationTimeToLive
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleError,)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleError",
        "event": "failed reset person authorization time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset person authorization time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset person authorization time to live error"
    }
