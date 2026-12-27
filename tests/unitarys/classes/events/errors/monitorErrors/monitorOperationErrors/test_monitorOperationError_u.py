"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.monitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorOperationError
    target = MonitorTarget()
    mothers = (MonitorOperationEvent, MonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "monitorOperationError",
        "event": "monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor operation error",
        "classDescription": "class contained all basic information/functinality of all monitor operation error of the core"
    }
