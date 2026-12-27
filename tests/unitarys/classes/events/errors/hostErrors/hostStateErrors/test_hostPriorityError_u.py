"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPriorityError
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "hostStateError",
        "event": "host priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of host priority error",
        "classDescription": "class contained all basic information/functinality of a host priority error"
    }
