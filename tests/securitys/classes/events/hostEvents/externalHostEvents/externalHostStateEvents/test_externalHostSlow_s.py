"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostSlow import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostSlow_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostSlow

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostSlow
    target = ExternalHostTarget()
