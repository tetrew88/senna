"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorCreated
    target = EventMonitorTarget()
