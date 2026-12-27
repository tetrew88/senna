"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostActiveError
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostStateError",
        "event": "host active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of host active error",
        "classDescription": "class contained all basic information/functinality of a host active error"
    }
