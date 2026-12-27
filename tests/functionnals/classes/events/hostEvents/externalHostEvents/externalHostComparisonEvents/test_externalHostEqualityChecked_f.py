"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostComparisonEvents.externalHostEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostEqualityChecked
    target = ExternalHostTarget()
