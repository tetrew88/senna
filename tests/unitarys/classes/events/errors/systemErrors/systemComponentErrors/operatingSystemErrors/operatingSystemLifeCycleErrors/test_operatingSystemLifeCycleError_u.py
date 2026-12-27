"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.operatingSystemLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemLifeCycleError
    target = OperatingSystemTarget()
    mothers = (SystemComponentLifeCycleError, OperatingSystemError)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleError",
        "event": "operating system life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of operating system life cycle error",
        "classDescription": "class contained all basic information/functinality of an operating system life cycle error"
    }
