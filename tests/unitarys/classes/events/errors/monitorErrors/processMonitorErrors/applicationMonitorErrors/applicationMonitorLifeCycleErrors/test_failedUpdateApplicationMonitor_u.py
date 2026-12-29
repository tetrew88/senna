"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedUpdateApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedUpdateProcessMonitor, ApplicationMonitorLifeCycleError)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleError",
        "event": "failed update application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update application monitor error"
    }
