"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorSourceNameUpdated
    target = MeasureMonitorTarget()