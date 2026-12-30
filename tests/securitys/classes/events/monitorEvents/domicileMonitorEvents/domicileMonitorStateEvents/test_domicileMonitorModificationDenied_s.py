"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorModificationDenied
    target = DomicileMonitorTarget()