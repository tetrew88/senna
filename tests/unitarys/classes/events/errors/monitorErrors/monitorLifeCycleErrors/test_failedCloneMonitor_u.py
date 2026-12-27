"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedCloneMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneMonitor
    target = MonitorTarget()
    mothers = (MonitorLifeCycleError,)
    defaultValues = {
        "eventType": "monitorLifeCycleError",
        "event": "failed clone monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone monitor error"
    }
