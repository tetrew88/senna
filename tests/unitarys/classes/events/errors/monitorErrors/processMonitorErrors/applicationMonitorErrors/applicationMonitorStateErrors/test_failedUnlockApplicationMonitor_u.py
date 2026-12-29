"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedUnlockApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedUnlockProcessMonitor, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationMonitorStateError",
        "event": "failed unlock application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock application monitor error"
    }
