"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemNotConform
    target = OperatingSystemTarget()
    mothers = (SystemComponentNotConform, OperatingSystemError)
    defaultValues = {
        "eventType": "operatingSystemError",
        "event": "operating system not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of operating system not conform error",
        "classDescription": "class contained all basic information/functinality of an operating system not conform error"
    }
