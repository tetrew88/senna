"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostError
    target = HostTarget()
    mothers = (HostEvent, ClassError)
    defaultValues = {
        "eventType": "hostError",
        "event": "host error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host error",
        "classDescription": "class contained all basic information/functinality of all host error of the core"
    }
