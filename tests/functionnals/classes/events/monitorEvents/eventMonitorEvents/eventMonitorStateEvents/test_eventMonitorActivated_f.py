"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorActivated
    target = EventMonitorTarget()
