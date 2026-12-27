"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorSourceNameUpdated
    target = MonitorTarget()
