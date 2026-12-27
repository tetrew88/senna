"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentReadOnlyError
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemComponentStateError",
        "event": "system component read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system component read only error",
        "classDescription": "class contained all basic information/functinality of a system component read only error"
    }
