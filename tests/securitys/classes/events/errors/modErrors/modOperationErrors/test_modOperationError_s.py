"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.modOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModOperationError
    target = ModTarget()
