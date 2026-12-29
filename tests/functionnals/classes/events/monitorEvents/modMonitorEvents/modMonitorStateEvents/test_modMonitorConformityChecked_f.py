"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorConformityChecked
    target = ModMonitorTarget()
