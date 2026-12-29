"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorModificationDenied
    target = EventMonitorTarget()
