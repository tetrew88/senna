"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorSourceNameUpdated
    target = ModMonitorTarget()
