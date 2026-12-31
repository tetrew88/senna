"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedUpdateElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementManager
    target = ElementManagerTarget()