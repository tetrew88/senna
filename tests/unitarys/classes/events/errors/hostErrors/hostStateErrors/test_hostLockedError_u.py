"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostLockedError
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostStateError",
        "event": "host locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of host locked error",
        "classDescription": "class contained all basic information/functinality of a host locked error"
    }
