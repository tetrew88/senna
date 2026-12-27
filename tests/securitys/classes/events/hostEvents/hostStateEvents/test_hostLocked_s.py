"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostLocked
    target = HostTarget()
