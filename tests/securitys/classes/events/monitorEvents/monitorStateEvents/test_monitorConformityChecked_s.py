"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorConformityChecked
    target = MonitorTarget()
