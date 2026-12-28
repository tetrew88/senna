"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModLockedError
    target = ModTarget()
