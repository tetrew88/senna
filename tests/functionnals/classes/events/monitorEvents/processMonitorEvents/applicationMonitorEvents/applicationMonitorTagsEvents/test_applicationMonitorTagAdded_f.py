"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorTagAdded
    target = ApplicationMonitorTarget()
