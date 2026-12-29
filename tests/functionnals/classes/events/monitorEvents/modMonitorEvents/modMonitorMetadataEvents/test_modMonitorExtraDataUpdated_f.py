"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorExtraDataUpdated
    target = ModMonitorTarget()
