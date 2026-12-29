"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorSourceNameUpdated
    target = ApplicationMonitorTarget()
