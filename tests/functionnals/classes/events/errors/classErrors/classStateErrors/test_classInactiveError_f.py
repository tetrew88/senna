"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassInactiveError
    target = MainClassTarget()
