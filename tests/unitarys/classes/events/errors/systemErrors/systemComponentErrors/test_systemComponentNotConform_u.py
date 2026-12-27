"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentNotConform
    target = SystemComponentTarget()
    mothers = (ClassNotConform, SystemComponentError)
    defaultValues = {
        "eventType": "systemComponentError",
        "event": "system component not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of system component not conform error",
        "classDescription": "class contained all basic information/functinality of a system component not conform error"
    }
