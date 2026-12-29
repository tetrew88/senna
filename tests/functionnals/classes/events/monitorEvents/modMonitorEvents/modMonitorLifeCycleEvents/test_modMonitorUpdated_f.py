"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorUpdated
    target = ModMonitorTarget()
