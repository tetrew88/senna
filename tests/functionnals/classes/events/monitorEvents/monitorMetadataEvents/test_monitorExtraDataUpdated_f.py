"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorExtraDataUpdated
    target = MonitorTarget()
