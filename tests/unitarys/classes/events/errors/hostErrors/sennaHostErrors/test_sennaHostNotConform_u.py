"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostNotConform
    target = SennaHostTarget()
    mothers = (HostNotConform, SennaHostError)
    defaultValues = {
        "eventType": "sennaHostError",
        "event": "senna host not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of senna host not conform error",
        "classDescription": "class contained all basic information/functinality of a senna host not conform error"
    }
