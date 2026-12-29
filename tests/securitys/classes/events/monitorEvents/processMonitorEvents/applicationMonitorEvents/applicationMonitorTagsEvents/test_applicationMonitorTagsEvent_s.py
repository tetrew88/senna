"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorTagsEvent
    target = ApplicationMonitorTarget()
