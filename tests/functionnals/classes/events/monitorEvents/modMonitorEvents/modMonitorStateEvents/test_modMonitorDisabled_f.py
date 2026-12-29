"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorDisabled
    target = ModMonitorTarget()
