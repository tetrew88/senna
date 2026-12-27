"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedCloneOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedCloneSystemComponent, OperatingSystemLifeCycleError)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleError",
        "event": "failed clone operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone operating system error",
        "classDescription": "class contained all basic information/functinality of a failed clone operating system error"
    }
