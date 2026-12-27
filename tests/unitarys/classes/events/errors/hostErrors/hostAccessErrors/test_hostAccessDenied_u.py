"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.hostAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostAccessDenied
    target = HostTarget()
    mothers = (HostAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "hostAccessError",
        "event": "host access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of host access denied error",
        "classDescription": "class contained all basic information/functinality of a host access denied error"
    }
