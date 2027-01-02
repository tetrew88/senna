"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.failedInspectChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectChildMode
    target = ChildModeTarget()
    mothers = (ChildModeAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "childModeAccessError",
        "event": "failed inspect child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect child mode error",
        "classDescription": "class contained all basic information/functinality of a failed inspect child mode error"
    }
