"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostAttributeNotConform
    target = HostTarget()
    mothers = (ClassAttributeNotConform, HostError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "hostError",
        "event": "host attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of host attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a host attribute not conform error"
    }
