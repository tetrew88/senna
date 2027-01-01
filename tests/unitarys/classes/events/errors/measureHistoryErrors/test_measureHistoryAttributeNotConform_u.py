"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryAttributeNotConform
    target = MeasureHistoryTarget()
    mothers = (ClassAttributeNotConform, MeasureHistoryError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "measureHistoryError",
        "event": "measure history attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of measure history attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a measure history attribute not conform error"
    }
