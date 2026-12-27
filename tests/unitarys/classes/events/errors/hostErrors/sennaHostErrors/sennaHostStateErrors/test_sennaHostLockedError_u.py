"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostLockedError
    target = SennaHostTarget()
    mothers = (HostLockedError, SennaHostStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaHostStateError",
        "event": "senna host locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of senna host locked error",
        "classDescription": "class contained all basic information/functinality of a senna host locked error"
    }
