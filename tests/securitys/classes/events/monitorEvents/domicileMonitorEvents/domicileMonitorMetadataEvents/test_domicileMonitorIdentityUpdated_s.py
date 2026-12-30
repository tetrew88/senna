"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorIdentityUpdated
    target = DomicileMonitorTarget()