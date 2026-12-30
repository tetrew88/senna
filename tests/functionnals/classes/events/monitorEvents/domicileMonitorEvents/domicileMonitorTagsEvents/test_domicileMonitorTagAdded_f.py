"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorTagsEvents.domicileMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorTagAdded
    target = DomicileMonitorTarget()