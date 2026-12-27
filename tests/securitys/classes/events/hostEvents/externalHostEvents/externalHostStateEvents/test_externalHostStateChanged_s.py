"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostStateChanged
    target = ExternalHostTarget()
