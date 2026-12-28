"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModLockedError
    target = ModTarget()
