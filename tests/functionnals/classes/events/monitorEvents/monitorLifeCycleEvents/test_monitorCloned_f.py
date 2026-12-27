"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorCloned
    target = MonitorTarget()
