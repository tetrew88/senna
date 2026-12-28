"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessNotConform
    target = SennaProcessTarget()
    mothers = (ProcessNotConform, SennaProcessError)
    defaultValues = {
        "eventType": "sennaProcessError",
        "event": "senna process not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of senna process not conform error",
        "classDescription": "class contained all basic information/functinality of a senna process not conform error"
    }
