"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.failedInspectApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedInspectProcessMonitor, ApplicationMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "applicationMonitorAccessError",
        "event": "failed inspect application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect application monitor error"
    }
