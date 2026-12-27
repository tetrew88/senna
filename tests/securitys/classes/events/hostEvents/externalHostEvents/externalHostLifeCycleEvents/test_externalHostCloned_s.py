"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostCloned
    target = ExternalHostTarget()
