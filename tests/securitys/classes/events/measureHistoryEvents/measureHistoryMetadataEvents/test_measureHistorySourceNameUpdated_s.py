"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistorySourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistorySourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistorySourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistorySourceNameUpdated
    target = MeasureHistoryTarget()
