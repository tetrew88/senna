"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostInitialized
    target = HostTarget()
