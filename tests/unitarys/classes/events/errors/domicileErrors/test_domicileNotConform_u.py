"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileNotConform
    target = DomicileTarget()
    mothers = (ClassNotConform, DomicileError)
    defaultValues = {
        "eventType": "domicileError",
        "event": "domicile not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of domicile not conform error",
        "classDescription": "class contained all basic information/functinality of a domicile not conform error"
    }