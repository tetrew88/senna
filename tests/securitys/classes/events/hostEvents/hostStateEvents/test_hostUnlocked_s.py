"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostUnlocked
    target = HostTarget()
