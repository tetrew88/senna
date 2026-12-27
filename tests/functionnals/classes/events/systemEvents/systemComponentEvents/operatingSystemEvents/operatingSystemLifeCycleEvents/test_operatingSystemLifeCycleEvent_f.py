"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemLifeCycleEvent
    target = OperatingSystemTarget()
