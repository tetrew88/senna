"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorDescriptionUpdated
    target = ModMonitorTarget()
