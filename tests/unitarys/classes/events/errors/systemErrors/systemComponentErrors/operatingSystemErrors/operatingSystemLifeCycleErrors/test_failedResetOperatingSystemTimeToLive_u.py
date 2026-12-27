"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedResetOperatingSystemTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetOperatingSystemTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetOperatingSystemTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetOperatingSystemTimeToLive
    target = OperatingSystemTarget()
    mothers = (FailedResetSystemComponentTimeToLive, OperatingSystemLifeCycleError)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleError",
        "event": "failed reset operating system time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset operating system time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset operating system time to live error"
    }
