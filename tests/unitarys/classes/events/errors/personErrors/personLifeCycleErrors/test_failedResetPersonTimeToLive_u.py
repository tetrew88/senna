"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedResetPersonTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetPersonTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetPersonTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetPersonTimeToLive
    target = PersonTarget()
    mothers = (PersonLifeCycleError,)
    defaultValues = {
        "eventType": "personLifeCycleError",
        "event": "failed reset person time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset person time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset person time to live error"
    }
