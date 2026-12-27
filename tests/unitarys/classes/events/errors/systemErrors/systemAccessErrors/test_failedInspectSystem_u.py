"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedInspectSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectSystem
    target = SystemTarget()
    mothers = (SystemAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "systemAccessError",
        "event": "failed inspect system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect system error",
        "classDescription": "class contained all basic information/functinality of a failed inspect system error"
    }
