"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedUpdatePersonAccessTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAccessTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAccessTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAccessTimeToLive
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleError,)
    defaultValues = {
        "eventType": "personAccessLifeCycleError",
        "event": "failed update person access time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person access time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update person access time to live error"
    }
