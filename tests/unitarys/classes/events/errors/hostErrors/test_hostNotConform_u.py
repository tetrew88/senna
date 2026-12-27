"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostNotConform
    target = HostTarget()
    mothers = (ClassNotConform, HostError)
    defaultValues = {
        "eventType": "hostError",
        "event": "host not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of host not conform error",
        "classDescription": "class contained all basic information/functinality of a host not conform error"
    }
