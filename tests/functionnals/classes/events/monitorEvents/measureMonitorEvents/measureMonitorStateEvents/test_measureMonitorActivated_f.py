"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorActivated
    target = MeasureMonitorTarget()