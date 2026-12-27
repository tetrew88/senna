"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemNotConform
    target = SystemTarget()
    mothers = (ClassNotConform, SystemError)
    defaultValues = {
        "eventType": "systemError",
        "event": "system not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of system not conform error",
        "classDescription": "class contained all basic information/functinality of a system not conform error"
    }
