"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedInitializeUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedInitializeMonitor, UserMonitorLifeCycleError)
    defaultValues = {
        "eventType": "userMonitorLifeCycleError",
        "event": "failed initialize user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize user monitor error"
    }
