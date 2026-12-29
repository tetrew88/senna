"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorTagsUpdated
    target = ApplicationMonitorTarget()
