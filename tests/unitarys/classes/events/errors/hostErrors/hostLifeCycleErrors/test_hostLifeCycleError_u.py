"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.hostLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostLifeCycleError
    target = HostTarget()
    mothers = (ClassLifeCycleError, HostError)
    defaultValues = {
        "eventType": "hostLifeCycleError",
        "event": "host life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host life cycle error",
        "classDescription": "class contained all basic information/functinality of all host life cycle error of the core"
    }
