"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostLost import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostLost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostLost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostLost
    target = ExternalHostTarget()
