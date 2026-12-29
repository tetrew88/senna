"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.applicationMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorAccessError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorAccessError, ApplicationMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "applicationMonitorAccessError",
        "event": "application monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of application monitor access error",
        "classDescription": "class contained all basic information/functinality of an application monitor access error"
    }
