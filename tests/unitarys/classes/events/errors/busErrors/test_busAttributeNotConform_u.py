"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_busAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusAttributeNotConform
    target = BusTarget()
    mothers = (ClassAttributeNotConform, BusError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "busError",
        "event": "bus attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of bus attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a bus attribute not conform error"
    }
