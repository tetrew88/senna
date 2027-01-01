"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.failedInspectBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectBus
    target = BusTarget()
    mothers = (BusAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "busAccessError",
        "event": "failed inspect bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect bus error",
        "classDescription": "class contained all basic information/functinality of a failed inspect bus error"
    }
