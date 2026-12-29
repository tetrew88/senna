"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorDescriptionUpdated
    target = ApplicationMonitorTarget()
