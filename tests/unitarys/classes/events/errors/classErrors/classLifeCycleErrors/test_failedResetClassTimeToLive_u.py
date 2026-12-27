"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedResetClassTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetClassTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetClassTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetClassTimeToLive
    target = MainClassTarget()
    mothers = (ClassLifeCycleError,)
    defaultValues = {
        "eventType": "classLifeCycleError",
        "event": "failed reset class time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset class time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset class time to live error"
    }
