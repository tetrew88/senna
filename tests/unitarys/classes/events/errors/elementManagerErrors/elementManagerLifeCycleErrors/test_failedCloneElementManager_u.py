"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedCloneElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleError,)
    defaultValues = {
        "eventType": "elementManagerLifeCycleError",
        "event": "failed clone element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone element manager error",
        "classDescription": "class contained all basic information/functinality of a failed clone element manager error"
    }