"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorDescriptionUpdated
    target = MonitorTarget()
