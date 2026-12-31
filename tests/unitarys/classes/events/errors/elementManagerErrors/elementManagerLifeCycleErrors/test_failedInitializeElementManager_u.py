"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedInitializeElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleError,)
    defaultValues = {
        "eventType": "elementManagerLifeCycleError",
        "event": "failed initialize element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize element manager error",
        "classDescription": "class contained all basic information/functinality of a failed initialize element manager error"
    }