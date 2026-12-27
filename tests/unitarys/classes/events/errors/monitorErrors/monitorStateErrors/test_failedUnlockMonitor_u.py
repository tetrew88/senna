"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedUnlockMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockMonitor
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "monitorStateError",
        "event": "failed unlock monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock monitor error"
    }
