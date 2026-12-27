"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedDisableHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableHost
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostStateError",
        "event": "failed disable host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable host error",
        "classDescription": "class contained all basic information/functinality of a failed disable host error"
    }
