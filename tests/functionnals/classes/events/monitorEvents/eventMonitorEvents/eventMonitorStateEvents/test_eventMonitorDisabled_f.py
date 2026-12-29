"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorDisabled
    target = EventMonitorTarget()
