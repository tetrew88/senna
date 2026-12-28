"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.modOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModOperationError
    target = ModTarget()
