"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassError
    target = MainClassTarget()
