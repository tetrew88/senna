"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorTagRemoved
    target = ApplicationMonitorTarget()
