"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostComparisonEvents.externalHostEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostEqualityChecked
    target = ExternalHostTarget()
