"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryIdentityUpdated
    target = MeasureHistoryTarget()
