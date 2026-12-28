"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modAccessEvents.modChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_modChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModChecksumVerified
    target = ModTarget()
