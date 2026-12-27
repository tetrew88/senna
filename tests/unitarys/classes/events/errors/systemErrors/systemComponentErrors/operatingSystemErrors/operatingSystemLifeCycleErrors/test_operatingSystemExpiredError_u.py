"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.operatingSystemExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemExpiredError
    target = OperatingSystemTarget()
    mothers = (SystemComponentExpiredError, OperatingSystemLifeCycleError)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleError",
        "event": "operating system expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of operating system expired error",
        "classDescription": "class contained all basic information/functinality of an operating system expired error"
    }
