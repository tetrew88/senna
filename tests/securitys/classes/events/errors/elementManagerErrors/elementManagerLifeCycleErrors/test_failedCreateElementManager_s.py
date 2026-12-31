"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedCreateElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateElementManager
    target = ElementManagerTarget()