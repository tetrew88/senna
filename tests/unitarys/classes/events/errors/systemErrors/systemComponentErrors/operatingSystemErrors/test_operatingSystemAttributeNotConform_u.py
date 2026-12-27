"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemAttributeNotConform
    target = OperatingSystemTarget()
    mothers = (SystemComponentAttributeNotConform, OperatingSystemError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "operatingSystemError",
        "event": "operating system attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of operating system attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an operating system attribute not conform error"
    }
