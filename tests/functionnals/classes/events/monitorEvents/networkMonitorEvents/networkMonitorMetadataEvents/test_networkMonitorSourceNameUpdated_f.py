"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorSourceNameUpdated
    target = NetworkMonitorTarget()
