"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedInitializeOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedInitializeSystemComponent, OperatingSystemLifeCycleError)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleError",
        "event": "failed initialize operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize operating system error",
        "classDescription": "class contained all basic information/functinality of a failed initialize operating system error"
    }
