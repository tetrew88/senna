"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorIdentityUpdated
    target = ModMonitorTarget()
