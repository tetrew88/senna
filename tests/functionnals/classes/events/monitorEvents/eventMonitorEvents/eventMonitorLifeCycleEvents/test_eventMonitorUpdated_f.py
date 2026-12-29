"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorUpdated
    target = EventMonitorTarget()
