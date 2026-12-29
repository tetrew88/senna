"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.applicationMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorAccessDenied
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorAccessDenied, ApplicationMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "applicationMonitorAccessError",
        "event": "application monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of application monitor access denied error",
        "classDescription": "class contained all basic information/functinality of an application monitor access denied error"
    }
