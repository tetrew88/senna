"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostDiscovered import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostDiscovered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostDiscovered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostDiscovered
    target = HostTarget()
