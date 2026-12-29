"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorTagsEvent
    target = ApplicationMonitorTarget()
