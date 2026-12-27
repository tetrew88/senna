"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostTagAdded
    target = HostTarget()
