"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostUnlockedError
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostStateError",
        "event": "host unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of host unlocked error",
        "classDescription": "class contained all basic information/functinality of a host unlocked error"
    }
