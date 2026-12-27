"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedUpdateMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMonitor
    target = MonitorTarget()
    mothers = (MonitorLifeCycleError,)
    defaultValues = {
        "eventType": "monitorLifeCycleError",
        "event": "failed update monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update monitor error"
    }
