"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostDiscovered import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostDiscovered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostDiscovered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostDiscovered
    target = ExternalHostTarget()
