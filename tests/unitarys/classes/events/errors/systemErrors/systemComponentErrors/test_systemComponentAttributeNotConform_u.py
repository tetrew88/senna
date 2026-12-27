"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentAttributeNotConform
    target = SystemComponentTarget()
    mothers = (ClassAttributeNotConform, SystemComponentError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "systemComponentError",
        "event": "system component attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of system component attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a system component attribute not conform error"
    }
