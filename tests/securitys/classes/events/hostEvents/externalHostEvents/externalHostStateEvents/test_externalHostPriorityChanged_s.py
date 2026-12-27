"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostPriorityChanged
    target = ExternalHostTarget()
