"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorActivated
    target = DomicileMonitorTarget()