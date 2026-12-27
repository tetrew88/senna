"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostDisabled
    target = HostTarget()
