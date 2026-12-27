"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorDescriptionUpdated
    target = MonitorTarget()
