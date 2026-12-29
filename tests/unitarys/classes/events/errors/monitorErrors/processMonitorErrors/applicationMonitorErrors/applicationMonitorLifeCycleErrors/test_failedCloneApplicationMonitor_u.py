"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedCloneApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedCloneProcessMonitor, ApplicationMonitorLifeCycleError)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleError",
        "event": "failed clone application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone application monitor error"
    }
