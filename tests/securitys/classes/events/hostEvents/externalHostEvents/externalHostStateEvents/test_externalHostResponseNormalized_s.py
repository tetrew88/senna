"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostResponseNormalized import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostResponseNormalized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostResponseNormalized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostResponseNormalized
    target = ExternalHostTarget()
