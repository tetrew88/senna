"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorCreated
    target = ModMonitorTarget()
