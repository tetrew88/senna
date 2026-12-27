"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostComparisonEvents.externalHostDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostDiffChecked
    target = ExternalHostTarget()
