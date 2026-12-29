"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedCreateUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedCreateMonitor, UserMonitorLifeCycleError)
    defaultValues = {
        "eventType": "userMonitorLifeCycleError",
        "event": "failed create user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create user monitor error"
    }
