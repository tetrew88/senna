"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedLockHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockHost
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostStateError",
        "event": "failed lock host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock host error",
        "classDescription": "class contained all basic information/functinality of a failed lock host error"
    }
