"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemReadOnlyError
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStateError",
        "event": "system read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system read only error",
        "classDescription": "class contained all basic information/functinality of a system read only error"
    }
