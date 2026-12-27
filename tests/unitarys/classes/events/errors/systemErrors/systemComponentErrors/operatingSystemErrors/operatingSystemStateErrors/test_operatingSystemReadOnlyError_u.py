"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemReadOnlyError
    target = OperatingSystemTarget()
    mothers = (SystemComponentReadOnlyError, OperatingSystemStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "operatingSystemStateError",
        "event": "operating system read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of operating system read only error",
        "classDescription": "class contained all basic information/functinality of an operating system read only error"
    }
