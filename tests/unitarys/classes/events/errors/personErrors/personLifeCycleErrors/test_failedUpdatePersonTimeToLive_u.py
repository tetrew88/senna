"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedUpdatePersonTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonTimeToLive
    target = PersonTarget()
    mothers = (PersonLifeCycleError,)
    defaultValues = {
        "eventType": "personLifeCycleError",
        "event": "failed update person time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update person time to live error"
    }
