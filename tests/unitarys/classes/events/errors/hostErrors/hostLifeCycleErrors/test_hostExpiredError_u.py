"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.hostExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostExpiredError
    target = HostTarget()
    mothers = (HostLifeCycleError,)
    defaultValues = {
        "eventType": "hostLifeCycleError",
        "event": "host expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of host expired error",
        "classDescription": "class contained all basic information/functinality of a host expired error"
    }
