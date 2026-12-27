"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostExpired
    target = ExternalHostTarget()
