"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.hostAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostAccessError
    target = HostTarget()
    mothers = (ClassAccessError, HostError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "hostAccessError",
        "event": "host access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of host access error",
        "classDescription": "class contained all basic information/functinality of all host access error of the core"
    }
