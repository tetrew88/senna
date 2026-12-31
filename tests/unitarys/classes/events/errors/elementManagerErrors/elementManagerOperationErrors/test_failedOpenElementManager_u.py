"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerOperationErrors.failedOpenElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedOpenElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedOpenElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedOpenElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerOperationError,)
    defaultValues = {
        "elementManagerAction": "open",
        "eventType": "elementManagerOperationError",
        "event": "failed open element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed open element manager error",
        "classDescription": "class contained all basic information/functinality of a failed open element manager error"
    }