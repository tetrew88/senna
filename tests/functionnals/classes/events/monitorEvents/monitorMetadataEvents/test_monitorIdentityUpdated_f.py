"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorIdentityUpdated
    target = MonitorTarget()
