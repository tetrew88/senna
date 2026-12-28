"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationAttributeNotConform
    target = ApplicationTarget()
    mothers = (ClassAttributeNotConform, ApplicationError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "applicationError",
        "event": "application attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of application attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an application attribute not conform error"
    }
