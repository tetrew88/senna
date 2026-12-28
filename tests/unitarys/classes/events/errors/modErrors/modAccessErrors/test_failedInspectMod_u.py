"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.failedInspectMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectMod
    target = ModTarget()
    mothers = (ModAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "modAccessError",
        "event": "failed inspect mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect mod error",
        "classDescription": "class contained all basic information/functinality of a failed inspect mod error"
    }
