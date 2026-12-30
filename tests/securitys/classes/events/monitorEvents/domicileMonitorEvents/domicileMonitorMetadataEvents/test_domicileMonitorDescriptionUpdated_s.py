"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorDescriptionUpdated
    target = DomicileMonitorTarget()