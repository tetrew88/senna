"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedResetHostTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetHostTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetHostTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetHostTimeToLive
    target = HostTarget()
    mothers = (HostLifeCycleError,)
    defaultValues = {
        "eventType": "hostLifeCycleError",
        "event": "failed reset host time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset host time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset host time to live error"
    }
