"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.operatingSystemAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemAccessError
    target = OperatingSystemTarget()
    mothers = (SystemComponentAccessError, OperatingSystemError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "operatingSystemAccessError",
        "event": "operating system access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of operating system access error",
        "classDescription": "class contained all basic information/functinality of an operating system access error"
    }
