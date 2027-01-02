"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessNotConform
    target = PersonAccessTarget()
    mothers = (ClassNotConform, PersonAccessError)
    defaultValues = {
        "eventType": "personAccessError",
        "event": "person access not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of person access not conform error",
        "classDescription": "class contained all basic information/functinality of a person access not conform error"
    }
