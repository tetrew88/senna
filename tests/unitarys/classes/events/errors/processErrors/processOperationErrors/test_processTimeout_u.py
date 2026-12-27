"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processTimeout import *
from tests.commons.commonTargetEventTests_u import *

class Test_processTimeout_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessTimeout

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessTimeout
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "waitedSeconds": 0.0,
        "processAction": "",
        "eventType": "processOperationError",
        "event": "process timeout",
        "eventCode": 408,
        "eventLevel": 2,
        "description": "instance of process timeout error",
        "classDescription": "class contained all basic information/functinality of a process timeout error"
    }
