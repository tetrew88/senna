"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostExpired
    target = HostTarget()
