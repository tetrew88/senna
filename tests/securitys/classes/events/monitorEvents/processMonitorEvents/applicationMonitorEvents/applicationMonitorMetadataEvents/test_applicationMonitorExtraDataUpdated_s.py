"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorExtraDataUpdated
    target = ApplicationMonitorTarget()
