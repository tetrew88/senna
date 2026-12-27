"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostStateChanged
    target = HostTarget()
