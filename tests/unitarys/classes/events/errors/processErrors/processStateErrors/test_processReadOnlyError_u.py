"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessReadOnlyError
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processStateError",
        "event": "process read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of process read only error",
        "classDescription": "class contained all basic information/functinality of a process read only error"
    }
