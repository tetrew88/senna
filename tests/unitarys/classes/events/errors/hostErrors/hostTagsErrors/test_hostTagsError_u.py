"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostTagsErrors.hostTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostTagsError
    target = HostTarget()
    mothers = (ClassTagsError, HostError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "hostTagsError",
        "event": "host tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host tags error",
        "classDescription": "class contained all basic information/functinality of all host tags error of the core"
    }
