"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedLockApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedLockProcessMonitor, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationMonitorStateError",
        "event": "failed lock application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock application monitor error"
    }
