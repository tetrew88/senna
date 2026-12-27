"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostInitialized
    target = ExternalHostTarget()
