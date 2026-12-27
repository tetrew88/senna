"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamAttributeNotConform
    target = RamTarget()
    mothers = (SystemStockageAttributeNotConform, RamError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "ramError",
        "event": "ram attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of ram attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a ram attribute not conform error"
    }
