"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorTagAdded
    target = ApplicationMonitorTarget()
