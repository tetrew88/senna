"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedCloneElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneElementManager
    target = ElementManagerTarget()