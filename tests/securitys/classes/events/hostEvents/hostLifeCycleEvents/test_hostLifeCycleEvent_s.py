"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostLifeCycleEvent
    target = HostTarget()
