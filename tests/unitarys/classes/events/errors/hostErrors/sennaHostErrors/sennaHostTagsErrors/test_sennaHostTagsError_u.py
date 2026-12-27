"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.sennaHostTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostTagsError
    target = SennaHostTarget()
    mothers = (HostTagsError, SennaHostError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "sennaHostTagsError",
        "event": "senna host tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna host tags error",
        "classDescription": "class contained all basic information/functinality of all senna host tags error of the core"
    }
