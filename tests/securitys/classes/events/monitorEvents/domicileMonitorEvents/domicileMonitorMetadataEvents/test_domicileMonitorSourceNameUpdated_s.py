"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorSourceNameUpdated
    target = DomicileMonitorTarget()