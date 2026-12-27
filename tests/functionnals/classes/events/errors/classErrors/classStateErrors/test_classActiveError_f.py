"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassActiveError
    target = MainClassTarget()
