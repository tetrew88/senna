"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedCreateElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleError,)
    defaultValues = {
        "eventType": "elementManagerLifeCycleError",
        "event": "failed create element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create element manager error",
        "classDescription": "class contained all basic information/functinality of a failed create element manager error"
    }