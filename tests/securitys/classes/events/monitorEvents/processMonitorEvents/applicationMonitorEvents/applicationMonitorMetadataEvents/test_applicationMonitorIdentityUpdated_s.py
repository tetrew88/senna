"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorIdentityUpdated
    target = ApplicationMonitorTarget()
