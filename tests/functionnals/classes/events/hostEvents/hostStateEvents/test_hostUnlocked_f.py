"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostUnlocked
    target = HostTarget()
