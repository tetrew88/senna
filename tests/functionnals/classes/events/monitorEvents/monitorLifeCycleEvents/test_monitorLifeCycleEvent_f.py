"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorLifeCycleEvent
    target = MonitorTarget()
