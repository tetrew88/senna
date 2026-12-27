"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostLost import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostLost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostLost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostLost
    target = HostTarget()
