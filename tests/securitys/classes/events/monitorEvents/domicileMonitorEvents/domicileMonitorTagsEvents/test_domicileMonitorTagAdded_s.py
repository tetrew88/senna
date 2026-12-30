"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorTagsEvents.domicileMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorTagAdded
    target = DomicileMonitorTarget()