"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostComparisonEvents.externalHostComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostComparisonEvent
    target = ExternalHostTarget()
