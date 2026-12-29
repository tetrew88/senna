"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedInitializeModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeModMonitor
    target = ModMonitorTarget()
    mothers = (FailedInitializeMonitor, ModMonitorLifeCycleError)
    defaultValues = {
        "eventType": "modMonitorLifeCycleError",
        "event": "failed initialize mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize mod monitor error"
    }
