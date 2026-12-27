"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostLoaded
    target = ExternalHostTarget()
