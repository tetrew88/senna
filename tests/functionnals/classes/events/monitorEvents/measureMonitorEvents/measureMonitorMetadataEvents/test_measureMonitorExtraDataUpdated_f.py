"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorExtraDataUpdated
    target = MeasureMonitorTarget()