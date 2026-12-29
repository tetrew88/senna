"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorTagRemoved
    target = ApplicationMonitorTarget()
