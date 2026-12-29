"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorUnregistered
    target = EventMonitorTarget()
