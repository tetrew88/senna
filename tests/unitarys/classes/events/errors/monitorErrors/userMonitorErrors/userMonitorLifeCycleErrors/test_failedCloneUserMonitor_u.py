"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedCloneUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedCloneMonitor, UserMonitorLifeCycleError)
    defaultValues = {
        "eventType": "userMonitorLifeCycleError",
        "event": "failed clone user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone user monitor error"
    }
