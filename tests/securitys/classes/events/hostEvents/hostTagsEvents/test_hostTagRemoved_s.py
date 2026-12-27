"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostTagRemoved
    target = HostTarget()
