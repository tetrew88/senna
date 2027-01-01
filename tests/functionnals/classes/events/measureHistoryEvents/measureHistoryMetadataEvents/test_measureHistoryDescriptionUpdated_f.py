"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryDescriptionUpdated
    target = MeasureHistoryTarget()
