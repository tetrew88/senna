"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorIdentityUpdated
    target = EventMonitorTarget()
