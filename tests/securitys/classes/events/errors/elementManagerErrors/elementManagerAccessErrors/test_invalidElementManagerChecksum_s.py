"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.invalidElementManagerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidElementManagerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidElementManagerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidElementManagerChecksum
    target = ElementManagerTarget()