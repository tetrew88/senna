"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostAttributeNotConform
    target = SennaHostTarget()
    mothers = (HostAttributeNotConform, SennaHostError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "sennaHostError",
        "event": "senna host attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of senna host attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a senna host attribute not conform error"
    }
