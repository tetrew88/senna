"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostDiscovered import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostDiscovered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostDiscovered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostDiscovered
    target = HostTarget()
