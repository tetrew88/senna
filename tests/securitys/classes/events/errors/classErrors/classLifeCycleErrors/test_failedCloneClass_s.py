"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedCloneClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneClass
    target = MainClassTarget()
