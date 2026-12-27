"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessLifeCycleEvent
    target = ProcessTarget()
