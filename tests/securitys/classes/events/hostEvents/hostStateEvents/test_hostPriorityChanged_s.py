"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPriorityChanged
    target = HostTarget()
