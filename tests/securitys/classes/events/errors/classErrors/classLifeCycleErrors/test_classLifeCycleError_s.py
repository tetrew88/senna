"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.classLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassLifeCycleError
    target = MainClassTarget()
