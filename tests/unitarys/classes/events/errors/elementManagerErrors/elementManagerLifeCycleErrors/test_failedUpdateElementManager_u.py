"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedUpdateElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleError,)
    defaultValues = {
        "eventType": "elementManagerLifeCycleError",
        "event": "failed update element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element manager error",
        "classDescription": "class contained all basic information/functinality of a failed update element manager error"
    }