"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorIdentityUpdated
    target = MonitorTarget()
