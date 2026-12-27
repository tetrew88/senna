"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.systemExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemExpiredError
    target = SystemTarget()
    mothers = (SystemLifeCycleError,)
    defaultValues = {
        "eventType": "systemLifeCycleError",
        "event": "system expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of system expired error",
        "classDescription": "class contained all basic information/functinality of a system expired error"
    }
