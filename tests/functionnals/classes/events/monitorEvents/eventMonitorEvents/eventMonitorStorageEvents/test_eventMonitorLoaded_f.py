"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorLoaded
    target = EventMonitorTarget()
