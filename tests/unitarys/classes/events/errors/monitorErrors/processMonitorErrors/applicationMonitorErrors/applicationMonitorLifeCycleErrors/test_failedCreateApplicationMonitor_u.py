"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedCreateApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedCreateProcessMonitor, ApplicationMonitorLifeCycleError)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleError",
        "event": "failed create application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create application monitor error"
    }
