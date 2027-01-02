"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.personExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonExpiredError
    target = PersonTarget()
    mothers = (PersonLifeCycleError,)
    defaultValues = {
        "eventType": "personLifeCycleError",
        "event": "person expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of person expired error",
        "classDescription": "class contained all basic information/functinality of a person expired error"
    }
