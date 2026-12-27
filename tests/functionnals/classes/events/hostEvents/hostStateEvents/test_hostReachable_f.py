"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostReachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostReachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostReachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostReachable
    target = HostTarget()