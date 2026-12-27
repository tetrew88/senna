"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentLockedError
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemComponentStateError",
        "event": "system component locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of system component locked error",
        "classDescription": "class contained all basic information/functinality of a system component locked error"
    }
