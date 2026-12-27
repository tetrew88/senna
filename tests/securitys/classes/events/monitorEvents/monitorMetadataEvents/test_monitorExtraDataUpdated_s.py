"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorExtraDataUpdated
    target = MonitorTarget()
