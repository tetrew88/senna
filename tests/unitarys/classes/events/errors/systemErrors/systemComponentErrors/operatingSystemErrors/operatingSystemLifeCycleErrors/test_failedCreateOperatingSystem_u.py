"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedCreateOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedCreateSystemComponent, OperatingSystemLifeCycleError)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleError",
        "event": "failed create operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create operating system error",
        "classDescription": "class contained all basic information/functinality of a failed create operating system error"
    }
