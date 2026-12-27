"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostLifeCycleEvent
    target = HostTarget()
