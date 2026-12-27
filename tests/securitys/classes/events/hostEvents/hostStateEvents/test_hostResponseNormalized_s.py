"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostResponseNormalized import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostResponseNormalized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostResponseNormalized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostResponseNormalized
    target = HostTarget()