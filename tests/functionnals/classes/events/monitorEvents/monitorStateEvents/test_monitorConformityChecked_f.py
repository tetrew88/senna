"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorConformityChecked
    target = MonitorTarget()
