"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedUpdateOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedUpdateSystemComponent, OperatingSystemLifeCycleError)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleError",
        "event": "failed update operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update operating system error",
        "classDescription": "class contained all basic information/functinality of a failed update operating system error"
    }
