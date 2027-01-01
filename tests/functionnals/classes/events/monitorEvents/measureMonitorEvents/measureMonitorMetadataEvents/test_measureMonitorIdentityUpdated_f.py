"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorIdentityUpdated
    target = MeasureMonitorTarget()