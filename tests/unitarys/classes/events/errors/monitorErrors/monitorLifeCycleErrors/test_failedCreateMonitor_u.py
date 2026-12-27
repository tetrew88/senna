"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedCreateMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateMonitor
    target = MonitorTarget()
    mothers = (MonitorLifeCycleError,)
    defaultValues = {
        "eventType": "monitorLifeCycleError",
        "event": "failed create monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create monitor error"
    }
