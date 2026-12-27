"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.classExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassExpiredError
    target = MainClassTarget()
