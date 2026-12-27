"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostSaved
    target = ExternalHostTarget()
