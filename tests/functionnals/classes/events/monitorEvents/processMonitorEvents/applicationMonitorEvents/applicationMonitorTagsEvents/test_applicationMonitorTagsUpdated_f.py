"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorTagsUpdated
    target = ApplicationMonitorTarget()
