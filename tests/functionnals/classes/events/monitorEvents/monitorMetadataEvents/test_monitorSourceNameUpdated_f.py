"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorSourceNameUpdated
    target = MonitorTarget()
