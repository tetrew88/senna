"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedUpdateHostTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostTimeToLive
    target = HostTarget()
    mothers = (HostLifeCycleError,)
    defaultValues = {
        "eventType": "hostLifeCycleError",
        "event": "failed update host time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update host time to live error"
    }
