"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.modNotAuthorized import *
from tests.commons.commonTargetEventTests_f import *

class Test_modNotAuthorized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModNotAuthorized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModNotAuthorized
    target = ModTarget()
