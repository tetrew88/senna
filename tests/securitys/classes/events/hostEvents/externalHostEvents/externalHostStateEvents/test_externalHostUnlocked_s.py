"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostUnlocked
    target = ExternalHostTarget()
