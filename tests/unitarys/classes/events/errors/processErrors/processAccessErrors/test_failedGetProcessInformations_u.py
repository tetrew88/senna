"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.failedGetProcessInformations import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetProcessInformations_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetProcessInformations

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetProcessInformations
    target = ProcessTarget()
    mothers = (ProcessAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "processAccessError",
        "event": "failed get process informations",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get process informations error",
        "classDescription": "class contained all basic information/functinality of a failed get process informations error"
    }
