"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorLoaded
    target = EventMonitorTarget()
