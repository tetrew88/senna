"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessComparisonEvents.sennaProcessComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessComparisonEvent
    target = SennaProcessTarget()
