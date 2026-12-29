"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorStateChanged
    target = EventMonitorTarget()
