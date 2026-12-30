"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorModificationDenied
    target = DomicileMonitorTarget()