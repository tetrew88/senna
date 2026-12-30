"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorTimeToLiveUpdated
    target = DomicileMonitorTarget()