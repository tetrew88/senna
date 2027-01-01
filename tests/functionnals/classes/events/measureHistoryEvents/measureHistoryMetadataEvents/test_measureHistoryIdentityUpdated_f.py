"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryIdentityUpdated
    target = MeasureHistoryTarget()
