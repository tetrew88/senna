"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPriorityChanged
    target = HostTarget()
