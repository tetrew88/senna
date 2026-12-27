"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostComparisonEvents.externalHostDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostDiffChecked
    target = ExternalHostTarget()
