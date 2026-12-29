"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorAccessEvents.modMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorInspected
    target = ModMonitorTarget()
