"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorModificationDenied
    target = MeasureMonitorTarget()