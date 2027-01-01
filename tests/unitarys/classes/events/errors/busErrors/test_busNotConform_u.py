"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_busNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusNotConform
    target = BusTarget()
    mothers = (ClassNotConform, BusError)
    defaultValues = {
        "eventType": "busError",
        "event": "bus not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of bus not conform error",
        "classDescription": "class contained all basic information/functinality of a bus not conform error"
    }
