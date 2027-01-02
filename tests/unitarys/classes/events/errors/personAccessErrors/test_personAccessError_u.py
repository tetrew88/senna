"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessError
    target = PersonAccessTarget()
    mothers = (PersonAccessEvent, ClassError)
    defaultValues = {
        "eventType": "personAccessError",
        "event": "person access error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access error",
        "classDescription": "class contained all basic information/functinality of all person access error of the core"
    }
