"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorActivated
    target = DomicileMonitorTarget()