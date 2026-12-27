"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostLocked
    target = ExternalHostTarget()
