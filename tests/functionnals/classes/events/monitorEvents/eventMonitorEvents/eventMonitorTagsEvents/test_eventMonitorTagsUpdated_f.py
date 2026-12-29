"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorTagsUpdated
    target = EventMonitorTarget()
