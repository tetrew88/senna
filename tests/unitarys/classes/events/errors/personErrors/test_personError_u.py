"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonError
    target = PersonTarget()
    mothers = (PersonEvent, ClassError)
    defaultValues = {
        "eventType": "personError",
        "event": "person error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person error",
        "classDescription": "class contained all basic information/functinality of all person error of the core"
    }
