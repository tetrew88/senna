"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedChangeHostState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHostState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHostState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHostState
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "hostStateError",
        "event": "failed change host state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change host state error",
        "classDescription": "class contained all basic information/functinality of a failed change host state error"
    }
