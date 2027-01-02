"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAttributeNotConform
    target = PersonTarget()
    mothers = (ClassAttributeNotConform, PersonError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "personError",
        "event": "person attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of person attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a person attribute not conform error"
    }
