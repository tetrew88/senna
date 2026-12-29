"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorStarted
    target = ModMonitorTarget()
