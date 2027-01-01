"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorIdentityUpdated
    target = MeasureMonitorTarget()