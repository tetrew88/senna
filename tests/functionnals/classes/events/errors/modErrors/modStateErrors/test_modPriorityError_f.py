"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModPriorityError
    target = ModTarget()
