"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostLost import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostLost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostLost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostLost
    target = HostTarget()
