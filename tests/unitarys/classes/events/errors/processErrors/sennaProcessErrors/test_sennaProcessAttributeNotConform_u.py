"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessAttributeNotConform
    target = SennaProcessTarget()
    mothers = (ProcessAttributeNotConform, SennaProcessError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "sennaProcessError",
        "event": "senna process attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of senna process attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a senna process attribute not conform error"
    }
