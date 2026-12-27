"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedLockMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockMonitor
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "monitorStateError",
        "event": "failed lock monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock monitor error"
    }
