"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostReachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostReachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostReachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostReachable
    target = HostTarget()