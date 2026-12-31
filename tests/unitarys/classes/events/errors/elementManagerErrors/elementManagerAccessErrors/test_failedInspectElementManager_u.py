"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.failedInspectElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "elementManagerAccessError",
        "event": "failed inspect element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect element manager error",
        "classDescription": "class contained all basic information/functinality of a failed inspect element manager error"
    }