"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassReadOnlyError
    target = MainClassTarget()
