"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedGetOperatingSystemInformations import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetOperatingSystemInformations_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetOperatingSystemInformations

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetOperatingSystemInformations
    target = OperatingSystemTarget()
    mothers = (FailedGetSystemComponentInformations, OperatingSystemAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "operatingSystemAccessError",
        "event": "failed get operating system informations",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get operating system informations error",
        "classDescription": "class contained all basic information/functinality of a failed get operating system informations error"
    }
