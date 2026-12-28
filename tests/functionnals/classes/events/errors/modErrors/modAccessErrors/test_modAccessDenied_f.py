"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.modAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_modAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModAccessDenied
    target = ModTarget()
