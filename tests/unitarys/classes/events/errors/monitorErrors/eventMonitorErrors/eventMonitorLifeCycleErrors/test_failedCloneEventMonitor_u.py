"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedCloneEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedCloneMonitor, EventMonitorLifeCycleError)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleError",
        "event": "failed clone event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone event monitor error"
    }
