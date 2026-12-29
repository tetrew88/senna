"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorStopped
    target = ModMonitorTarget()
