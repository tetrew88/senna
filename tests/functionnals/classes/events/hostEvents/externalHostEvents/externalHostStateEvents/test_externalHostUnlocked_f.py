"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostUnlocked
    target = ExternalHostTarget()
