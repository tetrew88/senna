"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorPriorityError
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "monitorStateError",
        "event": "monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of monitor priority error",
        "classDescription": "class contained all basic information/functinality of a monitor priority error"
    }
