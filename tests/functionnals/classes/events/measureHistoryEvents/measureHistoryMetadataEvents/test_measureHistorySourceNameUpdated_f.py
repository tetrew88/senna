"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistorySourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistorySourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistorySourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistorySourceNameUpdated
    target = MeasureHistoryTarget()
