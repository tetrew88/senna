"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedUpdateUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedUpdateMonitor, UserMonitorLifeCycleError)
    defaultValues = {
        "eventType": "userMonitorLifeCycleError",
        "event": "failed update user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update user monitor error"
    }
