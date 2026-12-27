"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedUpdateOperatingSystemTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateOperatingSystemTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateOperatingSystemTimeToLive
    target = OperatingSystemTarget()
    mothers = (FailedUpdateSystemComponentTimeToLive, OperatingSystemLifeCycleError)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleError",
        "event": "failed update operating system time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update operating system time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update operating system time to live error"
    }
