"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorEvent
    target = ApplicationMonitorTarget()
