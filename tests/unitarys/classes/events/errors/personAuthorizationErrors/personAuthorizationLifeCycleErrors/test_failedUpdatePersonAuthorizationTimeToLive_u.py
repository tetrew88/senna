"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedUpdatePersonAuthorizationTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAuthorizationTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAuthorizationTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAuthorizationTimeToLive
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleError,)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleError",
        "event": "failed update person authorization time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person authorization time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update person authorization time to live error"
    }
