"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedInitializeElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeElementManager
    target = ElementManagerTarget()