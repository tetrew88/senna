"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentLifeCycleEvent
    target = SystemComponentTarget()
