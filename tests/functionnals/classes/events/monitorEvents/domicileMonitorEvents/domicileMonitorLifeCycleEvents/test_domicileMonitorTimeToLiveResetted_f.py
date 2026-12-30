"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorTimeToLiveResetted
    target = DomicileMonitorTarget()