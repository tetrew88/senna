"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorAccessEvents.monitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorInspected
    target = MonitorTarget()
