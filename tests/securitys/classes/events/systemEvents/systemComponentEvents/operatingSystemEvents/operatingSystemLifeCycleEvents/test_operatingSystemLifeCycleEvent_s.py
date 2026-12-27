"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemLifeCycleEvent
    target = OperatingSystemTarget()
