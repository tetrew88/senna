"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryDescriptionUpdated
    target = MeasureHistoryTarget()
