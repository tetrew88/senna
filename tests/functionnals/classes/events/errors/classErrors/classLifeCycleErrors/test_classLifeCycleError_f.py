"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.classLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassLifeCycleError
    target = MainClassTarget()
