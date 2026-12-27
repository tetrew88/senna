"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostSlow import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostSlow_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostSlow

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostSlow
    target = HostTarget()