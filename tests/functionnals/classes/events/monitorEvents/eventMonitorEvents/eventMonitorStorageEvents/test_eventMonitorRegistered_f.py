"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorRegistered
    target = EventMonitorTarget()
