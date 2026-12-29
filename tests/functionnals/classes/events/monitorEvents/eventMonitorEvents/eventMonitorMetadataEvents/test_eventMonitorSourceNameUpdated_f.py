"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorSourceNameUpdated
    target = EventMonitorTarget()
