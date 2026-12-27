"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostLocked
    target = HostTarget()
