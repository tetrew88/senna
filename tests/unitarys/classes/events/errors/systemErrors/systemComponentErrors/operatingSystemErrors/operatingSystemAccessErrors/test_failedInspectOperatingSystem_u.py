"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedInspectOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedInspectSystemComponent, OperatingSystemAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "operatingSystemAccessError",
        "event": "failed inspect operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect operating system error",
        "classDescription": "class contained all basic information/functinality of a failed inspect operating system error"
    }
