"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamNotConform
    target = RamTarget()
    mothers = (SystemStockageNotConform, RamError)
    defaultValues = {
        "eventType": "ramError",
        "event": "ram not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of ram not conform error",
        "classDescription": "class contained all basic information/functinality of a ram not conform error"
    }
