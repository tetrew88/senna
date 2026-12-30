"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorTagsEvents.domicileMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorTagRemoved
    target = DomicileMonitorTarget()