"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryExtraDataUpdated
    target = MeasureHistoryTarget()
