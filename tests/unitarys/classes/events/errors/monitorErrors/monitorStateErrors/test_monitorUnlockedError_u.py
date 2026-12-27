"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorUnlockedError
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "monitorStateError",
        "event": "monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a monitor unlocked error"
    }
