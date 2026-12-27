"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedRefreshOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRefreshOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRefreshOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRefreshOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedRefreshSystemComponent, OperatingSystemLifeCycleError)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleError",
        "event": "failed refresh operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed refresh operating system error",
        "classDescription": "class contained all basic information/functinality of a failed refresh operating system error"
    }
