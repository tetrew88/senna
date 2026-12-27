"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostStateChanged
    target = HostTarget()
