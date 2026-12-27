"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostError
    target = SennaHostTarget()
    mothers = (SennaHostEvent, HostError)
    defaultValues = {
        "eventType": "sennaHostError",
        "event": "senna host error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host error",
        "classDescription": "class contained all basic information/functinality of all senna host error of the core"
    }
