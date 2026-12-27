"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedCloneClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneClass
    target = MainClassTarget()
