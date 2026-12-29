"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorSaved
    target = EventMonitorTarget()
