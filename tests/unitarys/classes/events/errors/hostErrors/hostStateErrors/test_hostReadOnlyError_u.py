"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostReadOnlyError
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostStateError",
        "event": "host read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of host read only error",
        "classDescription": "class contained all basic information/functinality of a host read only error"
    }
