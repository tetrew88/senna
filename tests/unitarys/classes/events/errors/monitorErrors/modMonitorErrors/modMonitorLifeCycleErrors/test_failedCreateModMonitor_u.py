"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedCreateModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateModMonitor
    target = ModMonitorTarget()
    mothers = (FailedCreateMonitor, ModMonitorLifeCycleError)
    defaultValues = {
        "eventType": "modMonitorLifeCycleError",
        "event": "failed create mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create mod monitor error"
    }
