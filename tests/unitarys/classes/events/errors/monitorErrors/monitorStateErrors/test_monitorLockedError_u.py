"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorLockedError
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "monitorStateError",
        "event": "monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of monitor locked error",
        "classDescription": "class contained all basic information/functinality of a monitor locked error"
    }
