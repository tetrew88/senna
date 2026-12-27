"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemAttributeNotConform
    target = SystemTarget()
    mothers = (ClassAttributeNotConform, SystemError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "systemError",
        "event": "system attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of system attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a system attribute not conform error"
    }
