"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.invalidElementManagerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidElementManagerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidElementManagerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidElementManagerChecksum
    target = ElementManagerTarget()