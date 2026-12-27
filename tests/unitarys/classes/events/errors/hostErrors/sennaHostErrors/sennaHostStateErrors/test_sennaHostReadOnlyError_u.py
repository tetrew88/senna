"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostReadOnlyError
    target = SennaHostTarget()
    mothers = (HostReadOnlyError, SennaHostStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaHostStateError",
        "event": "senna host read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of senna host read only error",
        "classDescription": "class contained all basic information/functinality of a senna host read only error"
    }
