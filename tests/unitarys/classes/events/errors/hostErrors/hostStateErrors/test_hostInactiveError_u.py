"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostInactiveError
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostStateError",
        "event": "host inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of host inactive error",
        "classDescription": "class contained all basic information/functinality of a host inactive error"
    }
