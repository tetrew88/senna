"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostReachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostReachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostReachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostReachable
    target = ExternalHostTarget()
