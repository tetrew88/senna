"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorActiveError
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "monitorStateError",
        "event": "monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of monitor active error",
        "classDescription": "class contained all basic information/functinality of a monitor active error"
    }
