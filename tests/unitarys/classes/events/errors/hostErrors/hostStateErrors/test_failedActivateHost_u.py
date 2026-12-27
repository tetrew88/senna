"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedActivateHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateHost
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostStateError",
        "event": "failed activate host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate host error",
        "classDescription": "class contained all basic information/functinality of a failed activate host error"
    }
