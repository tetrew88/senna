"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedCloneModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneModMonitor
    target = ModMonitorTarget()
    mothers = (FailedCloneMonitor, ModMonitorLifeCycleError)
    defaultValues = {
        "eventType": "modMonitorLifeCycleError",
        "event": "failed clone mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone mod monitor error"
    }
