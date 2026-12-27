"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedInspectSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "systemComponentAccessError",
        "event": "failed inspect system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect system component error",
        "classDescription": "class contained all basic information/functinality of a failed inspect system component error"
    }
