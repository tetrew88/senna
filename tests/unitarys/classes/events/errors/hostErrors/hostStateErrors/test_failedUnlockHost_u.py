"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedUnlockHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockHost
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostStateError",
        "event": "failed unlock host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock host error",
        "classDescription": "class contained all basic information/functinality of a failed unlock host error"
    }
