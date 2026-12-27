"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.classExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassExpiredError
    target = MainClassTarget()
