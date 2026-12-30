"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorExtraDataUpdated
    target = DomicileMonitorTarget()