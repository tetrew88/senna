"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassReadOnlyError
    target = MainClassTarget()
