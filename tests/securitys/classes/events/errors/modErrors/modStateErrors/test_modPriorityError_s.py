"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModPriorityError
    target = ModTarget()
