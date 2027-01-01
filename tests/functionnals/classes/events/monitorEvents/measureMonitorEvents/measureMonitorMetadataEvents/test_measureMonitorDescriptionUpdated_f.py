"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorDescriptionUpdated
    target = MeasureMonitorTarget()