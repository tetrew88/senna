"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedUpdateModTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModTimeToLive
    target = ModTarget()
    mothers = (ModLifeCycleError,)
    defaultValues = {
        "eventType": "modLifeCycleError",
        "event": "failed update mod time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update mod time to live error"
    }
