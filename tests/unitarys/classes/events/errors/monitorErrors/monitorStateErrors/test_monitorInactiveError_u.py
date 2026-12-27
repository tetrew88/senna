"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorInactiveError
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "monitorStateError",
        "event": "monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a monitor inactive error"
    }
