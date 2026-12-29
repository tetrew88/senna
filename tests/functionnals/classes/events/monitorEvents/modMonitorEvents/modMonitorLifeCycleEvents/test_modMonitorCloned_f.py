"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorCloned
    target = ModMonitorTarget()
