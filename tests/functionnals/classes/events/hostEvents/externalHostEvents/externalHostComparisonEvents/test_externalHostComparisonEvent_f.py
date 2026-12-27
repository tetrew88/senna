"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostComparisonEvents.externalHostComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostComparisonEvent
    target = ExternalHostTarget()
