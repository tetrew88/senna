"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modAccessEvents.modChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_modChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModChecksumVerified
    target = ModTarget()
