"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostAccessEvents.hostInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostInspected
    target = HostTarget()
