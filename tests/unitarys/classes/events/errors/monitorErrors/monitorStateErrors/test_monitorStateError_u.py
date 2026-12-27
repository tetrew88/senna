"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorStateError
    target = MonitorTarget()
    mothers = (ClassStateError, MonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "monitorStateError",
        "event": "monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor state error",
        "classDescription": "class contained all basic information/functinality of all monitor state error of the core"
    }
