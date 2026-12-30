"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorTimeToLiveResetted
    target = DomicileMonitorTarget()