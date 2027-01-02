"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_personNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonNotConform
    target = PersonTarget()
    mothers = (ClassNotConform, PersonError)
    defaultValues = {
        "eventType": "personError",
        "event": "person not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of person not conform error",
        "classDescription": "class contained all basic information/functinality of a person not conform error"
    }
