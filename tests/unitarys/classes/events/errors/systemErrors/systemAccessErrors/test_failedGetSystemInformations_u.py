"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedGetSystemInformations import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSystemInformations_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSystemInformations

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSystemInformations
    target = SystemTarget()
    mothers = (SystemAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "systemAccessError",
        "event": "failed get system informations",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get system informations error",
        "classDescription": "class contained all basic information/functinality of a failed get system informations error"
    }
