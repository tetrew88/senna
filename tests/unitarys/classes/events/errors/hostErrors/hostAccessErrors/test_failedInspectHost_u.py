"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.failedInspectHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectHost
    target = HostTarget()
    mothers = (HostAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "hostAccessError",
        "event": "failed inspect host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect host error",
        "classDescription": "class contained all basic information/functinality of a failed inspect host error"
    }
