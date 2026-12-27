"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedChangeHostPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHostPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHostPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHostPriority
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "hostStateError",
        "event": "failed change host priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change host priority error",
        "classDescription": "class contained all basic information/functinality of a failed change host priority error"
    }
