"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostCloned
    target = HostTarget()
