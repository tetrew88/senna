"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorCloned
    target = EventMonitorTarget()
