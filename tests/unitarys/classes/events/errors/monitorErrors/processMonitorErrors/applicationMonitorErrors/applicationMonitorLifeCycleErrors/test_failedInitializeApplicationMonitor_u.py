"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedInitializeApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedInitializeProcessMonitor, ApplicationMonitorLifeCycleError)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleError",
        "event": "failed initialize application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize application monitor error"
    }
