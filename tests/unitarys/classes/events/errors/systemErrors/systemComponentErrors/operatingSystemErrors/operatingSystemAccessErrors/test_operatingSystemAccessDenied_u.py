"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.operatingSystemAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemAccessDenied
    target = OperatingSystemTarget()
    mothers = (SystemComponentAccessDenied, OperatingSystemAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "operatingSystemAccessError",
        "event": "operating system access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of operating system access denied error",
        "classDescription": "class contained all basic information/functinality of an operating system access denied error"
    }
