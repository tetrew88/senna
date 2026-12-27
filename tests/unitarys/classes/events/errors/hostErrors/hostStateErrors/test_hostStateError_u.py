"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostStateError
    target = HostTarget()
    mothers = (ClassStateError, HostError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "hostStateError",
        "event": "host state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host state error",
        "classDescription": "class contained all basic information/functinality of all host state error of the core"
    }
