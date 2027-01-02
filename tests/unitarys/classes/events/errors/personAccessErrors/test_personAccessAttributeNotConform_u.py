"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessAttributeNotConform
    target = PersonAccessTarget()
    mothers = (ClassAttributeNotConform, PersonAccessError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "personAccessError",
        "event": "person access attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of person access attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a person access attribute not conform error"
    }
