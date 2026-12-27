"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassError
    target = MainClassTarget()
