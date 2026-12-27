"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemError
    target = OperatingSystemTarget()
    mothers = (OperatingSystemEvent, SystemComponentError)
    defaultValues = {
        "eventType": "operatingSystemError",
        "event": "operating system error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system error",
        "classDescription": "class contained all basic information/functinality of all operating system error of the core"
    }
