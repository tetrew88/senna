"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedInitializeMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeMonitor
    target = MonitorTarget()
    mothers = (MonitorLifeCycleError,)
    defaultValues = {
        "eventType": "monitorLifeCycleError",
        "event": "failed initialize monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize monitor error"
    }
